#!/usr/bin/env python3
"""
Modern Bedtime Story Maker - v5.0.0 Unified
===========================================

This script merges the polished graphical user interface from the premium
``bedtime_story_maker.py`` with the robust backend architecture of the
``improved_story_maker.py``. It keeps the single–file ease of
distribution while bringing stronger input validation, a consistent
object model for stories, and clearer separation of concerns into the
premium application.  The aim is to deliver a more maintainable and
secure product without sacrificing any of the features users expect from
the v4.0.0 release.

Key Improvements
----------------

* **StoryParameters**: A dataclass that validates all user inputs,
  including topic length, name presence, age range (1–12), language
  selection (English or French), and prohibition of unsafe topics.

* **StoryData**: A dataclass used to encapsulate generated stories
  consistently. Each story has an ID, title, content, and metadata such
  as creation time, language, and word count.

* **Integration**: The GUI now uses the StoryParameters class to
  validate form inputs before generating a story. If validation fails,
  the user receives a concise error message without crashing the
  application.

* **Backward Compatibility**: Existing offline/online generation
  methods, encryption, settings management, library handling, and UI
  components remain unchanged. The new classes are additive and do not
  break the previous behaviour.

The rest of this file is largely identical to the v4.0.0 Premium
implementation but with strategic hooks to leverage the refactored
backend components. Comments marked with ``# --- Unified`` highlight
where the integration occurs.
"""

import sys
import subprocess
import importlib
import os
from pathlib import Path
import json
import base64
import zlib
import datetime
import random
import uuid
import platform
import webbrowser
import textwrap
import itertools
import threading
import time
from io import BytesIO
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime as _dt

# --- Install and import optional dependencies ---

def install_and_import(package, import_name=None):
    """Install package if not available and import it."""
    if import_name is None:
        import_name = package
    try:
        return importlib.import_module(import_name)
    except ImportError:
        print(f"Installing {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            return importlib.import_module(import_name)
        except Exception as e:
            print(f"Warning: Could not install {package}: {e}")
            return None

customtkinter = install_and_import("customtkinter")
if not customtkinter:
    print("Error: CustomTkinter is required but could not be installed.")
    sys.exit(1)

PIL = install_and_import("Pillow", "PIL")
reportlab_canvas = None
reportlab_doc = None
reportlab_para = None
reportlab_styles = None
try:
    from reportlab.pdfgen import canvas as reportlab_canvas
    from reportlab.platypus import SimpleDocTemplate as reportlab_doc
    from reportlab.platypus import Paragraph as reportlab_para
    from reportlab.lib.styles import getSampleStyleSheet as reportlab_styles
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False

requests = install_and_import("requests")
REQUESTS_AVAILABLE = requests is not None

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# --- Unified backend data classes (from improved_story_maker.py) ---

APP_NAME = "Modern Bedtime Story Maker"
VERSION = "5.0.0 Unified"
CONFIG_DIR = Path.home() / ".bedtime_story_maker"
CONFIG_DIR.mkdir(exist_ok=True)

@dataclass
class StoryParameters:
    """
    Data class for story generation parameters with strong validation.

    Attributes
    ----------
    topic : str
        The subject or lesson of the story. Must be at least 3 characters.
    name : str
        The main character's name. Must not be empty.
    age : int
        Age of the child. Must be between 1 and 12 inclusive.
    language : str
        'en' for English or 'fr' for French.
    tone : str
        Tone of the story (e.g. 'gentle', 'adventurous').
    theme : str
        The story theme or template name.
    include_moral : bool
        Whether to append a moral lesson to the end of the story.
    length : str
        Desired length of the story ('short', 'standard', 'long').
    """
    topic: str
    name: str
    age: int
    language: str = "en"
    tone: str = "gentle"
    theme: str = "Magical Forest"
    include_moral: bool = True
    length: str = "standard"

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        """Validate story parameters and raise ValueError on failure."""
        errors: List[str] = []
        if not self.topic or len(self.topic.strip()) < 3:
            errors.append("Topic must be at least 3 characters long")
        if not self.name or len(self.name.strip()) < 1:
            errors.append("Name is required")
        if not isinstance(self.age, int) or not (1 <= self.age <= 12):
            errors.append("Age must be between 1 and 12")
        if self.language not in ["en", "fr"]:
            errors.append("Language must be 'en' or 'fr'")
        # Block inappropriate content
        blocked_terms = [
            "violence", "blood", "weapon", "kill", "hurt", "scary",
            "monster", "nightmare", "death", "disease", "hospital"
        ]
        topic_lower = self.topic.lower()
        for term in blocked_terms:
            if term in topic_lower:
                errors.append(f"Topic contains inappropriate content: {term}")
        if errors:
            raise ValueError("; ".join(errors))

@dataclass
class StoryData:
    """
    Data class representing a generated story.

    Attributes
    ----------
    id : str
        Unique identifier for the story (UUID4).
    title : str
        Story title.
    content : str
        Story body.
    parameters : StoryParameters
        Parameters used to generate the story.
    created_at : datetime
        Timestamp of creation.
    language : str
        Language of the story.
    word_count : int
        Number of words in the content.
    favorite : bool
        Whether the story is marked as a favorite in the library.
    """
    id: str
    title: str
    content: str
    parameters: StoryParameters
    created_at: _dt
    language: str
    word_count: int
    favorite: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'parameters': asdict(self.parameters),
            'created_at': self.created_at.isoformat(),
            'language': self.language,
            'word_count': self.word_count,
            'favorite': self.favorite
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StoryData':
        return cls(
            id=data['id'],
            title=data['title'],
            content=data['content'],
            parameters=StoryParameters(**data['parameters']),
            created_at=_dt.fromisoformat(data['created_at']),
            language=data['language'],
            word_count=data['word_count'],
            favorite=data.get('favorite', False)
        )

class StoryLibrary:
    """
    Manages a collection of stories, allowing addition, removal, and lookup.
    Uses the StoryData dataclass for consistency.
    """
    def __init__(self, library_path: Optional[Path] = None) -> None:
        self.library_path: Path = library_path or (CONFIG_DIR / "stories.json")
        self.stories: List[StoryData] = []
        self.load()

    def load(self) -> None:
        if self.library_path.exists():
            try:
                with open(self.library_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.stories = [StoryData.from_dict(item) for item in data]
            except Exception as e:
                print(f"Error loading story library: {e}")
                self.stories = []

    def save(self) -> None:
        try:
            data = [story.to_dict() for story in self.stories]
            with open(self.library_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving story library: {e}")

    def add_story(self, story: StoryData) -> None:
        # Avoid duplicates
        if any(s.id == story.id for s in self.stories):
            return
        self.stories.insert(0, story)
        self.save()

    def delete_story(self, story_id: str) -> bool:
        orig_len = len(self.stories)
        self.stories = [s for s in self.stories if s.id != story_id]
        if len(self.stories) < orig_len:
            self.save()
            return True
        return False

    def get_story(self, story_id: str) -> Optional[StoryData]:
        return next((s for s in self.stories if s.id == story_id), None)

    def search(self, query: str) -> List[StoryData]:
        if not query:
            return self.stories
        q = query.lower()
        return [s for s in self.stories if q in s.title.lower() or q in s.content.lower() or q in s.parameters.topic.lower() or q in s.parameters.name.lower()]

# --- Begin original premium implementation ---

"""
The remainder of this file contains the original Premium v4.0.0 code for the
GUI, settings management, encryption, content generation, and library
management.  Only minor changes have been made to integrate the
StoryParameters validation.  Integration points are marked with
``# --- Unified`` comments.
"""

import tkinter as tk
from tkinter import filedialog, messagebox

# Load embedded content JSON (template definitions) from the original script.
EMBEDDED_CONTENT_JSON = {
    "themes_en": [
        {
            "name": "The Magical Forest",
            "templates": {
                "intro": [
                    "In a magical forest where {adjective} trees whispered ancient secrets, lived a brave {character_type} named {name}.",
                    "Deep within the Enchanted Woods, {name} the {adjective} {character_type} discovered a shimmering pathway.",
                    "Once upon a time, in a forest filled with talking animals, {name} began an extraordinary adventure.",
                    "The morning mist revealed a hidden grove where {name}, a curious {character_type}, would find their destiny."
                ],
                "middle": [
                    "A wise owl appeared, carrying a magical {object} that glowed with mysterious power.",
                    "{name} followed a trail of golden leaves that led to an ancient, moss-covered door.",
                    "Suddenly, a friendly {creature} emerged from behind a giant mushroom, seeking help.",
                    "The forest began to hum with magic as {name} approached a crystal-clear spring."
                ],
                "climax": [
                    "The {creature} revealed that only {name}'s pure heart could activate the {object} and save the forest.",
                    "Behind the magical door, {name} discovered the Heart of the Forest and faced an important choice.",
                    "With courage and kindness, {name} helped the {creature} restore balance to their woodland home.",
                    "The {object} began to shine brighter as {name} made a selfless decision that would change everything."
                ],
                "moral": [
                    "And so {name} learned that true bravery comes from caring for others and protecting nature.",
                    "The adventure taught {name} that even the smallest acts of kindness can create the greatest magic.",
                    "From that day forward, {name} knew that friendship and courage could overcome any challenge.",
                    "{name} discovered that the real treasure was the wisdom gained and friends made along the way."
                ]
            }
        },
        {
            "name": "Space Explorer's Quest",
            "templates": {
                "intro": [
                    "Among the stars aboard the starship Nebula, Captain {name} prepared for the most important mission ever.",
                    "In the year 3025, young astronaut {name} received a mysterious signal from the Andromeda Galaxy.",
                    "The cosmic winds carried the spaceship Stardust as {name} navigated toward an unknown planet.",
                    "Commander {name}, the youngest {character_type} in the Space Academy, was chosen for a special quest."
                ],
                "middle": [
                    "An asteroid field of rainbow crystals appeared, each one singing a beautiful melody.",
                    "A friendly alien {creature} with silver wings sent a holographic message asking for assistance.",
                    "The ship's AI discovered an ancient space station floating near a purple nebula.",
                    "While exploring a moon made of ice, {name} found strange footprints leading to a hidden cave."
                ],
                "climax": [
                    "The {creature} needed {name}'s help to power their dying planet with the magical {object}.",
                    "Inside the space station, {name} found the key to intergalactic peace and friendship.",
                    "The ice cave revealed a garden of cosmic flowers that could heal any world in the universe.",
                    "With the power of the {object}, {name} was able to create a bridge between distant civilizations."
                ],
                "moral": [
                    "{name} learned that the universe is vast, but friendship knows no boundaries.",
                    "The journey showed {name} that curiosity and compassion lead to the greatest discoveries.",
                    "And so {name} understood that helping others creates connections across the stars.",
                    "The adventure proved that even in the endless cosmos, kindness lights the way home."
                ]
            }
        }
    ],
    "themes_fr": [
        {
            "name": "La Forêt Magique",
            "templates": {
                "intro": [
                    "Dans une forêt magique où des arbres {adjective} murmuraient des secrets anciens, vivait un brave {character_type} nommé {name}.",
                    "Au plus profond des Bois Enchantés, {name} le {character_type} {adjective} découvrit un sentier scintillant."
                ],
                "middle": [
                    "Un hibou sage apparut, portant un {object} magique qui brillait d'un pouvoir mystérieux.",
                    "{name} suivit une piste de feuilles dorées qui menait à une ancienne porte couverte de mousse."
                ],
                "climax": [
                    "La {creature} révéla que seul le cœur pur de {name} pouvait activer l'{object} et sauver la forêt.",
                    "Derrière la porte magique, {name} découvrit le Cœur de la Forêt et fit face à un choix important."
                ],
                "moral": [
                    "Ainsi {name} apprit que le vrai courage vient de la protection des autres et de la nature.",
                    "L'aventure enseigna à {name} que même les plus petits gestes de bonté créent la plus grande magie."
                ]
            }
        }
    ]
}

# Payload for embedding templates in a compressed form (unused here but kept
# for compatibility).
EMBEDDED_CONTENT_PAYLOAD = base64.b64encode(zlib.compress(json.dumps(EMBEDDED_CONTENT_JSON).encode('utf-8'))).decode('ascii')

# --- Encryption Manager (unchanged) ---
class EncryptionManager:
    """Handles encryption/decryption of sensitive data like API keys."""
    def __init__(self) -> None:
        self.key = self._get_or_create_key()
        self.cipher = Fernet(self.key) if self.key else None

    def _get_or_create_key(self):
        if not Fernet:
            return None
        machine_id = f"{platform.node()}{platform.system()}{platform.processor()}".encode()
        salt = base64.urlsafe_b64encode(machine_id[:16].ljust(16, b'0'))
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(b"bedtime_stories_key"))
        return key

    def encrypt(self, data: str) -> str:
        if not self.cipher or not data:
            return data
        try:
            encrypted = self.cipher.encrypt(data.encode())
            return base64.urlsafe_b64encode(encrypted).decode()
        except Exception:
            return data

    def decrypt(self, encrypted_data: str) -> str:
        if not self.cipher or not encrypted_data:
            return encrypted_data
        try:
            decoded = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted = self.cipher.decrypt(decoded)
            return decrypted.decode()
        except Exception:
            return encrypted_data

# --- Locale Manager (unchanged) ---
class LocaleManager:
    """Handles language translations for the entire UI."""
    def __init__(self, language='en'):
        self.locales = {
            'en': {
                "app_title": "Modern Bedtime Story Maker",
                "status_ready": "Ready",
                "new_story": "New Story",
                "generate_story": "Generate Story",
                "save_story": "Save Story",
                "settings": "Settings",
                "library": "Library",
                "preview": "Preview",
                "export": "Export",
                "search_placeholder": "Search stories...",
                "library_empty": "Your library is empty.\nGenerate a story to begin!",
                "topic_label": "Topic:",
                "name_label": "Name:",
                "age_label": "Age:",
                "language_label": "Language:",
                "tone_label": "Tone:",
                "theme_label": "Theme:",
                "include_moral": "Include Moral",
                "api_settings": "API Settings",
                "ui_settings": "Interface",
                "openai_key": "OpenAI API Key:",
                "claude_key": "Claude API Key:",
                "gemini_key": "Gemini API Key:",
                "deepseek_key": "DeepSeek API Key:",
                "generation_method": "Generation Method:",
                "appearance_mode": "Appearance:",
                "save_settings": "Save Settings",
                "cancel": "Cancel",
                "delete": "Delete",
                "favorite": "Favorite",
                "export_txt": "Export as TXT",
                "export_html": "Export as HTML",
                "export_pdf": "Export as PDF",
                "export_md": "Export as Markdown",
                "about": "About",
                "quit": "Quit"
            },
            'fr': {
                "app_title": "Générateur d'Histoires Moderne",
                "status_ready": "Prêt",
                "new_story": "Nouvelle Histoire",
                "generate_story": "Générer une Histoire",
                "save_story": "Sauvegarder",
                "settings": "Paramètres",
                "library": "Bibliothèque",
                "preview": "Aperçu",
                "export": "Exporter",
                "search_placeholder": "Rechercher des histoires...",
                "library_empty": "Votre bibliothèque est vide.\nCréez une histoire pour commencer!",
                "topic_label": "Sujet:",
                "name_label": "Nom:",
                "age_label": "Âge:",
                "language_label": "Langue:",
                "tone_label": "Ton:",
                "theme_label": "Thème:",
                "include_moral": "Inclure une Morale",
                "api_settings": "Paramètres API",
                "ui_settings": "Interface",
                "generation_method": "Méthode de Génération:",
                "appearance_mode": "Apparence:",
                "save_settings": "Enregistrer",
                "cancel": "Annuler"
            }
        }
        self.current_language = language
        self.observers: List[Any] = []

    def get(self, key, default=None):
        return self.locales.get(self.current_language, self.locales['en']).get(key, default or key)

    def set_language(self, language):
        if language in self.locales:
            self.current_language = language
            self.notify_observers()

    def register_observer(self, callback):
        self.observers.append(callback)

    def notify_observers(self):
        for callback in self.observers:
            try:
                callback()
            except Exception as e:
                print(f"Error notifying observer: {e}")

# --- Settings Manager (unchanged) ---
class SettingsManager:
    """Manages application settings with encryption for sensitive data."""
    def __init__(self) -> None:
        self.encryption = EncryptionManager()
        self.settings_path = self._get_settings_path()
        self.settings = {
            'language': 'en',
            'appearance_mode': 'System',
            'generation_method': 'Offline Templates',
            'export_path': str(Path.home()),
            'window_geometry': '1200x800',
            'api_keys': {
                'openai': '',
                'claude': '',
                'gemini': '',
                'deepseek': ''
            }
        }
        self.load()

    def _get_settings_path(self) -> Path:
        if platform.system() == "Windows":
            config_dir = Path(os.environ.get('APPDATA', Path.home())) / APP_NAME
        elif platform.system() == "Darwin":
            config_dir = Path.home() / "Library" / "Application Support" / APP_NAME
        else:
            config_dir = Path.home() / ".config" / APP_NAME
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir / "settings.json"

    def load(self):
        if self.settings_path.exists():
            try:
                with open(self.settings_path, 'r', encoding='utf-8') as f:
                    loaded_settings = json.load(f)
                    if 'api_keys' in loaded_settings:
                        for k, v in loaded_settings['api_keys'].items():
                            if v:
                                loaded_settings['api_keys'][k] = self.encryption.decrypt(v)
                    self.settings.update(loaded_settings)
            except Exception as e:
                print(f"Error loading settings: {e}")

    def save(self):
        try:
            settings_to_save = self.settings.copy()
            settings_to_save['api_keys'] = {}
            for k, v in self.settings['api_keys'].items():
                if v:
                    settings_to_save['api_keys'][k] = self.encryption.encrypt(v)
                else:
                    settings_to_save['api_keys'][k] = ''
            with open(self.settings_path, 'w', encoding='utf-8') as f:
                json.dump(settings_to_save, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        self.settings[key] = value
        self.save()

    def get_library_path(self) -> Path:
        if platform.system() == "Windows":
            library_dir = Path(os.environ.get('APPDATA', Path.home())) / APP_NAME
        elif platform.system() == "Darwin":
            library_dir = Path.home() / "Library" / "Application Support" / APP_NAME
        else:
            library_dir = Path.home() / ".config" / APP_NAME
        library_dir.mkdir(parents=True, exist_ok=True)
        return library_dir / "stories.json"

# --- Content Engine (unchanged except for improved validation hook) ---
class ContentEngine:
    """Generates stories using templates and API calls with uniqueness guarantees."""
    def __init__(self, settings_manager: SettingsManager) -> None:
        self.settings = settings_manager
        self.random = random.Random()
        self.templates: Dict[str, Any] = {}
        self.used_combinations: set = set()
        self.load_templates()

    def load_templates(self) -> None:
        try:
            decoded = zlib.decompress(base64.b64decode(EMBEDDED_CONTENT_PAYLOAD))
            self.templates = json.loads(decoded.decode('utf-8'))
        except Exception as e:
            print(f"Error loading templates: {e}")
            self.templates = {"themes_en": [], "themes_fr": []}

    def get_available_themes(self, language: str = 'en') -> List[str]:
        theme_key = f"themes_{language}"
        return [theme['name'] for theme in self.templates.get(theme_key, [])]

    def generate_story_offline(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Generate story using offline templates with guaranteed uniqueness."""
        language = params.get('language', 'en')
        theme_name = params.get('theme', '')
        theme_key = f"themes_{language}"
        available_themes = self.templates.get(theme_key, [])
        selected_theme = next((t for t in available_themes if t['name'] == theme_name), None)
        if not selected_theme:
            selected_theme = available_themes[0] if available_themes else None
            if not selected_theme:
                return {"error": f"No themes available for language '{language}'"}
        unique_seed = f"{params}{datetime.datetime.now().isoformat()}{random.random()}"
        self.random.seed(unique_seed)
        max_attempts = 50
        for attempt in range(max_attempts):
            try:
                placeholders = {
                    'name': params.get('name', 'Hero'),
                    'topic': params.get('topic', 'Adventure'),
                    'age': params.get('age', 'young'),
                    'adjective': params.get('tone', 'brave').lower(),
                    'creature': self.random.choice(['dragon', 'unicorn', 'phoenix', 'fairy', 'wizard']),
                    'object': self.random.choice(['crystal', 'key', 'scroll', 'gem', 'wand']),
                    'character_type': 'child'
                }
                templates = selected_theme['templates']
                intro = self.random.choice(templates['intro']).format(**placeholders)
                middle = self.random.choice(templates['middle']).format(**placeholders)
                climax = self.random.choice(templates['climax']).format(**placeholders)
                moral = ""
                if params.get('include_moral', True) and 'moral' in templates:
                    moral = self.random.choice(templates['moral']).format(**placeholders)
                story_parts = [intro, middle, climax]
                if moral:
                    story_parts.append(moral)
                story_text = "\n\n".join(story_parts)
                story_hash = hash(story_text)
                if story_hash not in self.used_combinations:
                    self.used_combinations.add(story_hash)
                    title = f"{params.get('topic', 'The Adventure').title()} - A Story for {params.get('name', 'You')}"
                    return {
                        'id': str(uuid.uuid4()),
                        'title': title,
                        'text': story_text,
                        'timestamp': datetime.datetime.now().isoformat(),
                        'language': language,
                        'theme': theme_name,
                        'tags': [theme_name, params.get('tone', 'default')],
                        'length': len(story_text.split()),
                        'favorite': False,
                        'params': params,
                        'generation_method': 'Offline Templates'
                    }
                else:
                    self.random.seed(f"{unique_seed}_{attempt}")
            except Exception as e:
                print(f"Error in story generation attempt {attempt}: {e}")
                continue
        return self._create_fallback_story(params)

    def generate_story_online(self, params: Dict[str, Any], api_provider: str = 'openai') -> Dict[str, Any]:
        api_key = self.settings.get('api_keys', {}).get(api_provider, '')
        if not api_key or not REQUESTS_AVAILABLE:
            return self.generate_story_offline(params)
        try:
            if api_provider == 'openai':
                return self._generate_openai_story(params, api_key)
            elif api_provider == 'gemini':
                return self._generate_gemini_story(params, api_key)
            else:
                return self.generate_story_offline(params)
        except Exception as e:
            print(f"API generation failed: {e}")
            return self.generate_story_offline(params)

    def _generate_openai_story(self, params, api_key):
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        prompt = f"""Create a bedtime story with these details:\n        - Topic: {params.get('topic', 'adventure')}\n        - Main character: {params.get('name', 'Hero')}\n        - Age: {params.get('age', 'young')}\n        - Tone: {params.get('tone', 'gentle')}\n        - Theme: {params.get('theme', 'magical')}\n        - Language: {params.get('language', 'en')}\n        {'- Include a moral lesson' if params.get('include_moral', True) else ''}\n        Make it engaging, age-appropriate, and around 200-300 words."""
        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [
                {'role': 'system', 'content': "You are a creative children's story writer."},
                {'role': 'user', 'content': prompt}
            ],
            'max_tokens': 500,
            'temperature': 0.8
        }
        response = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            story_text = result['choices'][0]['message']['content'].strip()
            title = f"{params.get('topic', 'The Adventure').title()} - A Story for {params.get('name', 'You')}"
            return {
                'id': str(uuid.uuid4()),
                'title': title,
                'text': story_text,
                'timestamp': datetime.datetime.now().isoformat(),
                'language': params.get('language', 'en'),
                'theme': params.get('theme', 'custom'),
                'tags': [params.get('theme', 'custom'), params.get('tone', 'default')],
                'length': len(story_text.split()),
                'favorite': False,
                'params': params,
                'generation_method': 'OpenAI API'
            }
        else:
            raise Exception(f"API request failed: {response.status_code}")

    def _generate_gemini_story(self, params, api_key):
        return self.generate_story_offline(params)

    def _create_fallback_story(self, params):
        name = params.get('name', 'Hero')
        topic = params.get('topic', 'Adventure')
        story_text = f"""Once upon a time, there was a brave child named {name} who loved {topic.lower()}.\n\nOne day, {name} discovered something magical that would change everything. With courage and kindness, {name} faced the challenge and learned an important lesson.\n\nAnd they all lived happily ever after."""
        if params.get('include_moral', True):
            story_text += f"\n\nThe story teaches us that with bravery and a kind heart, we can overcome any challenge."
        return {
            'id': str(uuid.uuid4()),
            'title': f"{topic.title()} - A Story for {name}",
            'text': story_text,
            'timestamp': datetime.datetime.now().isoformat(),
            'language': params.get('language', 'en'),
            'theme': 'Simple Tale',
            'tags': ['fallback', 'simple'],
            'length': len(story_text.split()),
            'favorite': False,
            'params': params,
            'generation_method': 'Fallback'
        }

    def generate_story(self, params: Dict[str, Any]) -> Dict[str, Any]:
        method = self.settings.get('generation_method', 'Offline Templates')
        if method == 'OpenAI API':
            return self.generate_story_online(params, 'openai')
        elif method == 'Gemini API':
            return self.generate_story_online(params, 'gemini')
        else:
            return self.generate_story_offline(params)

# --- Library Manager (unchanged) ---
class LibraryManager:
    """Manages the story library with CRUD operations."""
    def __init__(self, settings_manager: SettingsManager) -> None:
        self.settings = settings_manager
        self.stories: List[Dict[str, Any]] = []
        self.library_path: Path = settings_manager.get_library_path()
        self.last_deleted: Optional[Dict[str, Any]] = None
        self.load()

    def load(self) -> None:
        if self.library_path.exists():
            try:
                with open(self.library_path, 'r', encoding='utf-8') as f:
                    self.stories = json.load(f)
            except Exception as e:
                print(f"Error loading library: {e}")
                self.stories = []

    def save(self) -> None:
        try:
            if self.library_path.exists():
                backup_path = self.library_path.with_suffix('.bak')
                self.library_path.rename(backup_path)
            with open(self.library_path, 'w', encoding='utf-8') as f:
                json.dump(self.stories, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving library: {e}")

    def add_story(self, story_data: Dict[str, Any]) -> None:
        existing_index = next((i for i, s in enumerate(self.stories) if s['id'] == story_data['id']), None)
        if existing_index is not None:
            self.stories[existing_index] = story_data
        else:
            self.stories.insert(0, story_data)
        self.save()

    def delete_story(self, story_id: str) -> bool:
        story = self.get_story(story_id)
        if story:
            self.last_deleted = story.copy()
            self.stories = [s for s in self.stories if s['id'] != story_id]
            self.save()
            return True
        return False

    def get_story(self, story_id: str) -> Optional[Dict[str, Any]]:
        return next((s for s in self.stories if s['id'] == story_id), None)

# --- Main Application GUI (mostly unchanged, with validation hook) ---
class BedtimeStoryMakerApp(customtkinter.CTk):
    """Main application class for the Unified Bedtime Story Maker."""
    def __init__(self) -> None:
        super().__init__()
        self.locale = LocaleManager()
        self.settings = SettingsManager()
        self.library_manager = LibraryManager(self.settings)
        self.content_engine = ContentEngine(self.settings)
        self.title(self.locale.get('app_title'))
        self.geometry(self.settings.get('window_geometry'))
        customtkinter.set_appearance_mode(self.settings.get('appearance_mode', 'System'))
        customtkinter.set_default_color_theme('blue')
        # Root layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        # Side navigation
        self.nav_frame = customtkinter.CTkFrame(self, width=200, corner_radius=0)
        self.nav_frame.grid(row=0, column=0, sticky="nsew")
        self.nav_frame.grid_rowconfigure(7, weight=1)
        # Nav buttons
        self.new_button = customtkinter.CTkButton(self.nav_frame, text=self.locale.get('new_story'), command=self.show_new)
        self.new_button.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.library_button = customtkinter.CTkButton(self.nav_frame, text=self.locale.get('library'), command=self.show_library)
        self.library_button.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.settings_button = customtkinter.CTkButton(self.nav_frame, text=self.locale.get('settings'), command=self.show_settings)
        self.settings_button.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        # Main content area (will stack frames)
        self.container = customtkinter.CTkFrame(self)
        self.container.grid(row=0, column=1, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        # Frames
        self.new_story_frame = NewStoryFrame(self.container, self)
        self.library_frame = LibraryFrame(self.container, self)
        self.settings_frame = SettingsFrame(self.container, self)
        self.current_frame = None
        self.show_new()
        self.bind("<Configure>", self.on_resize)
        self.after(100, self.update_language)

    def on_resize(self, event) -> None:
        self.settings.set('window_geometry', f"{self.winfo_width()}x{self.winfo_height()}")

    def show_new(self) -> None:
        self.new_story_frame.tkraise()
        self.current_frame = self.new_story_frame

    def show_library(self) -> None:
        self.library_frame.refresh()
        self.library_frame.tkraise()
        self.current_frame = self.library_frame

    def show_settings(self) -> None:
        self.settings_frame.tkraise()
        self.current_frame = self.settings_frame

    def update_language(self) -> None:
        lang = self.settings.get('language', 'en')
        self.locale.set_language(lang)
        self.title(self.locale.get('app_title'))
        # Update nav button labels
        self.new_button.configure(text=self.locale.get('new_story'))
        self.library_button.configure(text=self.locale.get('library'))
        self.settings_button.configure(text=self.locale.get('settings'))
        # Notify frames
        self.new_story_frame.refresh_text()
        self.library_frame.refresh_text()
        self.settings_frame.refresh_text()
        self.after(10000, self.update_language)

    def show_status(self, message: str, error: bool = False) -> None:
        if error:
            messagebox.showerror("Error", message)
        else:
            messagebox.showinfo("Info", message)

    def run(self) -> None:
        self.mainloop()

# --- New Story Frame ---
class NewStoryFrame(customtkinter.CTkFrame):
    """Frame for creating new stories."""
    def __init__(self, parent, app: BedtimeStoryMakerApp) -> None:
        super().__init__(parent)
        self.app = app
        self.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(5, weight=1)
        self.grid_columnconfigure(0, weight=1)
        # Form variables
        self.topic_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.language_var = tk.StringVar(value='en')
        self.tone_var = tk.StringVar(value='gentle')
        self.theme_var = tk.StringVar()
        self.moral_var = tk.BooleanVar(value=True)
        # Form fields
        self.topic_label = customtkinter.CTkLabel(self, text=self.app.locale.get('topic_label'))
        self.topic_label.grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        self.topic_entry = customtkinter.CTkEntry(self, textvariable=self.topic_var)
        self.topic_entry.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.name_label = customtkinter.CTkLabel(self, text=self.app.locale.get('name_label'))
        self.name_label.grid(row=2, column=0, padx=20, pady=(0, 5), sticky="w")
        self.name_entry = customtkinter.CTkEntry(self, textvariable=self.name_var)
        self.name_entry.grid(row=3, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.age_label = customtkinter.CTkLabel(self, text=self.app.locale.get('age_label'))
        self.age_label.grid(row=4, column=0, padx=20, pady=(0, 5), sticky="w")
        self.age_entry = customtkinter.CTkEntry(self, textvariable=self.age_var)
        self.age_entry.grid(row=5, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.language_label = customtkinter.CTkLabel(self, text=self.app.locale.get('language_label'))
        self.language_label.grid(row=6, column=0, padx=20, pady=(0, 5), sticky="w")
        self.language_combo = customtkinter.CTkComboBox(self, values=['en', 'fr'], variable=self.language_var, command=self.update_themes)
        self.language_combo.grid(row=7, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.tone_label = customtkinter.CTkLabel(self, text=self.app.locale.get('tone_label'))
        self.tone_label.grid(row=8, column=0, padx=20, pady=(0, 5), sticky="w")
        self.tone_combo = customtkinter.CTkComboBox(self, values=['gentle', 'adventurous', 'calm'], variable=self.tone_var)
        self.tone_combo.grid(row=9, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.theme_label = customtkinter.CTkLabel(self, text=self.app.locale.get('theme_label'))
        self.theme_label.grid(row=10, column=0, padx=20, pady=(0, 5), sticky="w")
        themes = self.app.content_engine.get_available_themes(self.language_var.get())
        self.theme_combo = customtkinter.CTkComboBox(self, values=themes, variable=self.theme_var)
        self.theme_combo.grid(row=11, column=0, padx=20, pady=(0, 15), sticky="ew")
        if themes:
            self.theme_var.set(themes[0])
        self.moral_check = customtkinter.CTkCheckBox(self, text=self.app.locale.get('include_moral'), variable=self.moral_var)
        self.moral_check.grid(row=12, column=0, padx=20, pady=(0, 15), sticky="w")
        self.generate_button = customtkinter.CTkButton(self, text=self.app.locale.get('generate_story'), command=self.generate_story)
        self.generate_button.grid(row=13, column=0, padx=20, pady=(0, 20), sticky="ew")
        self.preview_frame = customtkinter.CTkFrame(self)
        self.preview_frame.grid(row=14, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.preview_frame.grid_rowconfigure(1, weight=1)
        self.preview_frame.grid_columnconfigure(0, weight=1)
        self.preview_label = customtkinter.CTkLabel(self.preview_frame, text=self.app.locale.get('preview'))
        self.preview_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
        self.story_text = customtkinter.CTkTextbox(self.preview_frame, font=customtkinter.CTkFont(size=14, family="Georgia"), wrap="word", state="disabled")
        self.story_text.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.progress_bar = customtkinter.CTkProgressBar(self.preview_frame)
        # Threading
        self.generation_thread: Optional[threading.Thread] = None

    def update_themes(self, *args) -> None:
        language = self.language_var.get()
        themes = self.app.content_engine.get_available_themes(language)
        self.theme_combo.configure(values=themes)
        if themes:
            self.theme_var.set(themes[0])

    def get_form_data(self) -> Dict[str, Any]:
        return {
            'topic': self.topic_var.get().strip(),
            'name': self.name_var.get().strip(),
            'age': self.age_var.get().strip(),
            'language': self.language_var.get(),
            'tone': self.tone_var.get(),
            'theme': self.theme_var.get(),
            'include_moral': self.moral_var.get()
        }

    def generate_story(self) -> None:
        form_data = self.get_form_data()
        # Convert age to integer if possible
        try:
            form_data['age'] = int(form_data['age'])
        except Exception:
            self.app.show_status("Age must be a number", error=True)
            return
        # --- Unified: validate inputs using StoryParameters ---
        try:
            params = StoryParameters(
                topic=form_data['topic'],
                name=form_data['name'],
                age=form_data['age'],
                language=form_data['language'],
                tone=form_data['tone'],
                theme=form_data['theme'],
                include_moral=form_data['include_moral'],
                length='standard'
            )
        except ValueError as ve:
            # Show validation errors to the user
            self.app.show_status(str(ve), error=True)
            return
        # If validation passes, proceed with generation
        self.generate_button.configure(state="disabled", text=self.app.locale.get('generate_story') + "...")
        self.progress_bar.grid(row=2, column=0, padx=10, pady=(5, 10), sticky="ew")
        self.progress_bar.start()
        self.generation_thread = threading.Thread(
            target=self._generate_story_thread,
            args=(form_data,),
            daemon=True
        )
        self.generation_thread.start()

    def _generate_story_thread(self, form_data) -> None:
        try:
            story_data = self.app.content_engine.generate_story(form_data)
            self.after(0, self._on_story_generated, story_data)
        except Exception as e:
            self.after(0, self._on_story_failed, e)

    def _on_story_generated(self, story_data: Dict[str, Any]) -> None:
        self.generate_button.configure(state="normal", text=self.app.locale.get('generate_story'))
        self.progress_bar.stop()
        self.progress_bar.grid_forget()
        # Display story text
        self.story_text.configure(state="normal")
        self.story_text.delete("1.0", "end")
        self.story_text.insert("1.0", story_data['text'])
        self.story_text.configure(state="disabled")
        # Add to library
        self.app.library_manager.add_story(story_data)
        self.app.show_status("Story generated and saved to library")

    def _on_story_failed(self, error) -> None:
        self.generate_button.configure(state="normal", text=self.app.locale.get('generate_story'))
        self.progress_bar.stop()
        self.progress_bar.grid_forget()
        self.app.show_status(f"Error generating story: {error}", error=True)

    def refresh_text(self) -> None:
        # Update labels when language changes
        self.topic_label.configure(text=self.app.locale.get('topic_label'))
        self.name_label.configure(text=self.app.locale.get('name_label'))
        self.age_label.configure(text=self.app.locale.get('age_label'))
        self.language_label.configure(text=self.app.locale.get('language_label'))
        self.tone_label.configure(text=self.app.locale.get('tone_label'))
        self.theme_label.configure(text=self.app.locale.get('theme_label'))
        self.moral_check.configure(text=self.app.locale.get('include_moral'))
        self.generate_button.configure(text=self.app.locale.get('generate_story'))
        self.preview_label.configure(text=self.app.locale.get('preview'))

# --- Library Frame ---
class LibraryFrame(customtkinter.CTkFrame):
    """Frame for viewing and managing saved stories."""
    def __init__(self, parent, app: BedtimeStoryMakerApp) -> None:
        super().__init__(parent)
        self.app = app
        self.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.search_var = tk.StringVar()
        self.search_entry = customtkinter.CTkEntry(self, textvariable=self.search_var)
        self.search_entry.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.search_var.trace_add('write', lambda *args: self.refresh())
        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.scrollbar = customtkinter.CTkScrollbar(self, command=self.canvas.yview)
        self.scrollable_frame = customtkinter.CTkFrame(self.canvas)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.grid(row=1, column=0, sticky="nsew")
        self.scrollbar.grid(row=1, column=1, sticky="ns")
        self.refresh()

    def refresh(self) -> None:
        search_term = self.search_var.get().strip().lower()
        stories = self.app.library_manager.stories
        if search_term:
            stories = [s for s in stories if search_term in s['title'].lower() or search_term in s.get('text', '').lower()]
        # Clear existing
        for child in self.scrollable_frame.winfo_children():
            child.destroy()
        if not stories:
            label = customtkinter.CTkLabel(self.scrollable_frame, text=self.app.locale.get('library_empty'))
            label.grid(row=0, column=0, padx=20, pady=20)
            return
        for idx, story in enumerate(stories):
            frame = customtkinter.CTkFrame(self.scrollable_frame, corner_radius=10)
            frame.grid(row=idx, column=0, padx=10, pady=10, sticky="ew")
            frame.grid_columnconfigure(0, weight=1)
            title_label = customtkinter.CTkLabel(frame, text=story['title'], font=customtkinter.CTkFont(size=14, weight="bold"))
            title_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
            length_label = customtkinter.CTkLabel(frame, text=f"{story['length']} words", font=customtkinter.CTkFont(size=12))
            length_label.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
            btn_frame = customtkinter.CTkFrame(frame, fg_color="transparent")
            btn_frame.grid(row=0, column=1, rowspan=2, padx=10, pady=5, sticky="e")
            view_btn = customtkinter.CTkButton(btn_frame, text=self.app.locale.get('preview'), command=lambda s=story: self.view_story(s), width=80)
            view_btn.grid(row=0, column=0, padx=5)
            delete_btn = customtkinter.CTkButton(btn_frame, text=self.app.locale.get('delete'), command=lambda i=story['id']: self.delete_story(i), width=80)
            delete_btn.grid(row=0, column=1, padx=5)

    def view_story(self, story):
        popup = customtkinter.CTkToplevel(self)
        popup.title(story['title'])
        popup.geometry("600x400")
        popup.grid_rowconfigure(0, weight=1)
        popup.grid_columnconfigure(0, weight=1)
        text = customtkinter.CTkTextbox(popup, font=customtkinter.CTkFont(size=14, family="Georgia"), wrap="word", state="normal")
        text.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        text.insert("1.0", story['text'])
        text.configure(state="disabled")
    def delete_story(self, story_id):
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this story?"):
            if self.app.library_manager.delete_story(story_id):
                self.refresh()
                self.app.show_status("Story deleted")

    def refresh_text(self):
        self.search_entry.configure(placeholder_text=self.app.locale.get('search_placeholder'))

# --- Settings Frame ---
class SettingsFrame(customtkinter.CTkFrame):
    """Frame for application settings."""
    def __init__(self, parent, app: BedtimeStoryMakerApp) -> None:
        super().__init__(parent)
        self.app = app
        self.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)
        # UI settings
        self.appearance_label = customtkinter.CTkLabel(self, text=self.app.locale.get('appearance_mode'))
        self.appearance_label.grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        self.appearance_var = tk.StringVar(value=self.app.settings.get('appearance_mode'))
        self.appearance_combo = customtkinter.CTkComboBox(self, values=["System", "Dark", "Light"], variable=self.appearance_var)
        self.appearance_combo.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="ew")
        # Generation method
        self.generation_label = customtkinter.CTkLabel(self, text=self.app.locale.get('generation_method'))
        self.generation_label.grid(row=2, column=0, padx=20, pady=(0, 5), sticky="w")
        self.generation_var = tk.StringVar(value=self.app.settings.get('generation_method'))
        self.generation_combo = customtkinter.CTkComboBox(self, values=["Offline Templates", "OpenAI API", "Gemini API"], variable=self.generation_var)
        self.generation_combo.grid(row=3, column=0, padx=20, pady=(0, 15), sticky="ew")
        # Language selection
        self.language_label = customtkinter.CTkLabel(self, text=self.app.locale.get('language_label'))
        self.language_label.grid(row=4, column=0, padx=20, pady=(0, 5), sticky="w")
        self.language_var = tk.StringVar(value=self.app.settings.get('language'))
        self.language_combo = customtkinter.CTkComboBox(self, values=["en", "fr"], variable=self.language_var)
        self.language_combo.grid(row=5, column=0, padx=20, pady=(0, 15), sticky="ew")
        # API keys
        api_frame = customtkinter.CTkFrame(self)
        api_frame.grid(row=6, column=0, padx=20, pady=(0, 15), sticky="ew")
        api_frame.grid_columnconfigure(1, weight=1)
        openai_label = customtkinter.CTkLabel(api_frame, text=self.app.locale.get('openai_key'))
        openai_label.grid(row=0, column=0, sticky="e", padx=(0,5), pady=5)
        self.openai_var = tk.StringVar(value=self.app.settings.get('api_keys').get('openai', ''))
        openai_entry = customtkinter.CTkEntry(api_frame, textvariable=self.openai_var)
        openai_entry.grid(row=0, column=1, sticky="ew", pady=5)
        claude_label = customtkinter.CTkLabel(api_frame, text=self.app.locale.get('claude_key'))
        claude_label.grid(row=1, column=0, sticky="e", padx=(0,5), pady=5)
        self.claude_var = tk.StringVar(value=self.app.settings.get('api_keys').get('claude', ''))
        claude_entry = customtkinter.CTkEntry(api_frame, textvariable=self.claude_var)
        claude_entry.grid(row=1, column=1, sticky="ew", pady=5)
        gemini_label = customtkinter.CTkLabel(api_frame, text=self.app.locale.get('gemini_key'))
        gemini_label.grid(row=2, column=0, sticky="e", padx=(0,5), pady=5)
        self.gemini_var = tk.StringVar(value=self.app.settings.get('api_keys').get('gemini', ''))
        gemini_entry = customtkinter.CTkEntry(api_frame, textvariable=self.gemini_var)
        gemini_entry.grid(row=2, column=1, sticky="ew", pady=5)
        deepseek_label = customtkinter.CTkLabel(api_frame, text=self.app.locale.get('deepseek_key'))
        deepseek_label.grid(row=3, column=0, sticky="e", padx=(0,5), pady=5)
        self.deepseek_var = tk.StringVar(value=self.app.settings.get('api_keys').get('deepseek', ''))
        deepseek_entry = customtkinter.CTkEntry(api_frame, textvariable=self.deepseek_var)
        deepseek_entry.grid(row=3, column=1, sticky="ew", pady=5)
        # Save button
        save_button = customtkinter.CTkButton(self, text=self.app.locale.get('save_settings'), command=self.save_settings)
        save_button.grid(row=7, column=0, padx=20, pady=(0, 20), sticky="ew")

    def save_settings(self) -> None:
        self.app.settings.set('appearance_mode', self.appearance_var.get())
        self.app.settings.set('generation_method', self.generation_var.get())
        self.app.settings.set('language', self.language_var.get())
        # Save API keys
        api_keys = {
            'openai': self.openai_var.get().strip(),
            'claude': self.claude_var.get().strip(),
            'gemini': self.gemini_var.get().strip(),
            'deepseek': self.deepseek_var.get().strip()
        }
        self.app.settings.set('api_keys', api_keys)
        self.app.show_status("Settings saved")
        self.app.update_language()

    def refresh_text(self) -> None:
        self.appearance_label.configure(text=self.app.locale.get('appearance_mode'))
        self.generation_label.configure(text=self.app.locale.get('generation_method'))
        self.language_label.configure(text=self.app.locale.get('language_label'))
        # Update API labels
        # API labels are not stored, but we could update them here if needed

# Entry point
if __name__ == "__main__":
    app = BedtimeStoryMakerApp()
    app.run()