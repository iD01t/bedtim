#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modern Bedtime Story Maker - v4.0.0 Premium
A modern desktop application for generating, managing, and exporting personalized bedtime stories.
Created with CustomTkinter for a modern React-style interface.

This file contains the full, single-file implementation of the application.
It automatically handles dependencies and provides offline/online story generation.
"""

import sys
import subprocess
import importlib
import os
from pathlib import Path

# Auto-install dependencies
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

# Install required packages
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

# Standard library imports
import tkinter as tk
from tkinter import filedialog, messagebox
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
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Try to install cryptography if not available
try:
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    CRYPTO_AVAILABLE = True
except ImportError:
    crypto_module = install_and_import("cryptography")
    if crypto_module:
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        CRYPTO_AVAILABLE = True
    else:
        CRYPTO_AVAILABLE = False

# Set CustomTkinter appearance
customtkinter.set_appearance_mode("System")  # Modes: "System", "Dark", "Light"
customtkinter.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

# --- Constants ---
VERSION = "v4.0.0 Premium"
APP_NAME = "Modern Bedtime Story Maker"
SETTINGS_FILE = "settings.json"
LIBRARY_FILE = "stories.json"
AUTHOR = "iD01t Productions"
CONTACT_EMAIL = "admin@id01t.store"
COPYRIGHT_YEAR = "2025"

# --- Embedded Content ---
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

EMBEDDED_CONTENT_PAYLOAD = base64.b64encode(zlib.compress(json.dumps(EMBEDDED_CONTENT_JSON).encode('utf-8'))).decode('ascii')

# --- Encryption Manager ---
class EncryptionManager:
    """Handles encryption/decryption of sensitive data like API keys."""
    
    def __init__(self):
        self.key = self._get_or_create_key()
        self.cipher = Fernet(self.key) if CRYPTO_AVAILABLE else None

    def _get_or_create_key(self):
        """Generate or retrieve encryption key based on machine-specific data."""
        if not CRYPTO_AVAILABLE:
            return None
        
        # Create a machine-specific salt
        machine_id = f"{platform.node()}{platform.system()}{platform.processor()}".encode()
        salt = base64.urlsafe_b64encode(machine_id[:16].ljust(16, b'0'))
        
        # Derive key from machine-specific data
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(b"bedtime_stories_key"))
        return key

    def encrypt(self, data: str) -> str:
        """Encrypt a string and return base64 encoded result."""
        if not self.cipher or not data:
            return data
        try:
            encrypted = self.cipher.encrypt(data.encode())
            return base64.urlsafe_b64encode(encrypted).decode()
        except Exception:
            return data

    def decrypt(self, encrypted_data: str) -> str:
        """Decrypt a base64 encoded encrypted string."""
        if not self.cipher or not encrypted_data:
            return encrypted_data
        try:
            decoded = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted = self.cipher.decrypt(decoded)
            return decrypted.decode()
        except Exception:
            return encrypted_data

# --- Locale Manager ---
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
        self.observers = []

    def get(self, key, default=None):
        """Get a localized string."""
        return self.locales.get(self.current_language, self.locales['en']).get(key, default or key)

    def set_language(self, language):
        """Change the current language and notify observers."""
        if language in self.locales:
            self.current_language = language
            self.notify_observers()

    def register_observer(self, callback):
        """Register a callback for language changes."""
        self.observers.append(callback)

    def notify_observers(self):
        """Notify all registered observers of language change."""
        for callback in self.observers:
            try:
                callback()
            except Exception as e:
                print(f"Error notifying observer: {e}")

# --- Settings Manager ---
class SettingsManager:
    """Manages application settings with encryption for sensitive data."""
    
    def __init__(self):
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

    def _get_settings_path(self):
        """Get platform-specific settings path."""
        if platform.system() == "Windows":
            config_dir = Path(os.environ.get('APPDATA', Path.home())) / APP_NAME
        elif platform.system() == "Darwin":
            config_dir = Path.home() / "Library" / "Application Support" / APP_NAME
        else:
            config_dir = Path.home() / ".config" / APP_NAME
        
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir / SETTINGS_FILE

    def load(self):
        """Load settings from file."""
        if self.settings_path.exists():
            try:
                with open(self.settings_path, 'r', encoding='utf-8') as f:
                    loaded_settings = json.load(f)
                    # Decrypt API keys
                    if 'api_keys' in loaded_settings:
                        for key, value in loaded_settings['api_keys'].items():
                            if value:
                                loaded_settings['api_keys'][key] = self.encryption.decrypt(value)
                    self.settings.update(loaded_settings)
            except Exception as e:
                print(f"Error loading settings: {e}")

    def save(self):
        """Save settings to file with encrypted API keys."""
        try:
            settings_to_save = self.settings.copy()
            # Encrypt API keys before saving
            settings_to_save['api_keys'] = {}
            for key, value in self.settings['api_keys'].items():
                if value:
                    settings_to_save['api_keys'][key] = self.encryption.encrypt(value)
                else:
                    settings_to_save['api_keys'][key] = ''
            
            with open(self.settings_path, 'w', encoding='utf-8') as f:
                json.dump(settings_to_save, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def get(self, key, default=None):
        """Get a setting value."""
        return self.settings.get(key, default)

    def set(self, key, value):
        """Set a setting value."""
        self.settings[key] = value

    def get_library_path(self):
        """Get the path for the stories library."""
        return self.settings_path.parent / LIBRARY_FILE

# --- Content Engine ---
class ContentEngine:
    """Generates stories using templates and API calls with uniqueness guarantees."""
    
    def __init__(self, settings_manager):
        self.settings = settings_manager
        self.random = random.Random()
        self.templates = {}
        self.used_combinations = set()  # Track used combinations for uniqueness
        self.load_templates()

    def load_templates(self):
        """Load story templates from embedded data."""
        try:
            decoded = zlib.decompress(base64.b64decode(EMBEDDED_CONTENT_PAYLOAD))
            self.templates = json.loads(decoded.decode('utf-8'))
        except Exception as e:
            print(f"Error loading templates: {e}")
            self.templates = {"themes_en": [], "themes_fr": []}

    def get_available_themes(self, language='en'):
        """Get list of available themes for a language."""
        theme_key = f"themes_{language}"
        return [theme['name'] for theme in self.templates.get(theme_key, [])]

    def generate_story_offline(self, params):
        """Generate story using offline templates with guaranteed uniqueness."""
        language = params.get('language', 'en')
        theme_name = params.get('theme', '')
        
        # Find the theme
        theme_key = f"themes_{language}"
        available_themes = self.templates.get(theme_key, [])
        selected_theme = next((t for t in available_themes if t['name'] == theme_name), None)
        
        if not selected_theme:
            if available_themes:
                selected_theme = available_themes[0]  # Fallback to first theme
            else:
                return {"error": f"No themes available for language '{language}'"}

        # Generate unique seed for randomization
        unique_seed = f"{params}{datetime.datetime.now().isoformat()}{random.random()}"
        self.random.seed(unique_seed)

        # Ensure uniqueness by trying different combinations
        max_attempts = 50
        for attempt in range(max_attempts):
            try:
                # Create placeholders
                placeholders = {
                    'name': params.get('name', 'Hero'),
                    'topic': params.get('topic', 'Adventure'),
                    'age': params.get('age', 'young'),
                    'adjective': params.get('tone', 'brave').lower(),
                    'creature': self.random.choice(['dragon', 'unicorn', 'phoenix', 'fairy', 'wizard']),
                    'object': self.random.choice(['crystal', 'key', 'scroll', 'gem', 'wand']),
                    'character_type': 'child'
                }

                # Select random segments
                templates = selected_theme['templates']
                intro = self.random.choice(templates['intro']).format(**placeholders)
                middle = self.random.choice(templates['middle']).format(**placeholders)
                climax = self.random.choice(templates['climax']).format(**placeholders)
                
                moral = ""
                if params.get('include_moral', True) and 'moral' in templates:
                    moral = self.random.choice(templates['moral']).format(**placeholders)

                # Create story text
                story_parts = [intro, middle, climax]
                if moral:
                    story_parts.append(moral)
                
                story_text = "\n\n".join(story_parts)
                
                # Check for uniqueness
                story_hash = hash(story_text)
                if story_hash not in self.used_combinations:
                    self.used_combinations.add(story_hash)
                    
                    # Generate title
                    title = f"{params.get('topic', 'The Adventure')} - A Story for {params.get('name', 'You')}"
                    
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
                    # Regenerate with different seed
                    self.random.seed(f"{unique_seed}_{attempt}")
                    
            except Exception as e:
                print(f"Error in story generation attempt {attempt}: {e}")
                continue
        
        # If all attempts failed, return a simple fallback
        return self._create_fallback_story(params)

    def generate_story_online(self, params, api_provider='openai'):
        """Generate story using online API with fallback to offline."""
        api_key = self.settings.get('api_keys', {}).get(api_provider, '')
        if not api_key or not REQUESTS_AVAILABLE:
            return self.generate_story_offline(params)

        try:
            if api_provider == 'openai':
                return self._generate_openai_story(params, api_key)
            elif api_provider == 'gemini':
                return self._generate_gemini_story(params, api_key)
            # Add other providers as needed
            else:
                return self.generate_story_offline(params)
        except Exception as e:
            print(f"API generation failed: {e}")
            return self.generate_story_offline(params)

    def _generate_openai_story(self, params, api_key):
        """Generate story using OpenAI API."""
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        prompt = f"""Create a bedtime story with these details:
        - Topic: {params.get('topic', 'adventure')}
        - Main character: {params.get('name', 'Hero')}
        - Age: {params.get('age', 'young')}
        - Tone: {params.get('tone', 'gentle')}
        - Theme: {params.get('theme', 'magical')}
        - Language: {params.get('language', 'en')}
        {"- Include a moral lesson" if params.get('include_moral', True) else ""}
        
        Make it engaging, age-appropriate, and around 200-300 words."""

        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [
                {'role': 'system', 'content': 'You are a creative children\'s story writer.'},
                {'role': 'user', 'content': prompt}
            ],
            'max_tokens': 500,
            'temperature': 0.8
        }

        response = requests.post('https://api.openai.com/v1/chat/completions', 
                               headers=headers, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            story_text = result['choices'][0]['message']['content'].strip()
            
            title = f"{params.get('topic', 'The Adventure')} - A Story for {params.get('name', 'You')}"
            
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
        """Generate story using Google Gemini API."""
        # Placeholder for Gemini API integration
        # In a real implementation, you would use the Gemini API endpoint
        return self.generate_story_offline(params)

    def _create_fallback_story(self, params):
        """Create a simple fallback story when all else fails."""
        name = params.get('name', 'Hero')
        topic = params.get('topic', 'Adventure')
        
        story_text = f"""Once upon a time, there was a brave child named {name} who loved {topic.lower()}. 

One day, {name} discovered something magical that would change everything. With courage and kindness, {name} faced the challenge and learned an important lesson.

And they all lived happily ever after."""

        if params.get('include_moral', True):
            story_text += f"\n\nThe story teaches us that with bravery and a kind heart, we can overcome any challenge."

        return {
            'id': str(uuid.uuid4()),
            'title': f"{topic} - A Story for {name}",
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

    def generate_story(self, params):
        """Main story generation method."""
        method = self.settings.get('generation_method', 'Offline Templates')
        
        if method == 'OpenAI API':
            return self.generate_story_online(params, 'openai')
        elif method == 'Gemini API':
            return self.generate_story_online(params, 'gemini')
        else:
            return self.generate_story_offline(params)

# --- Library Manager ---
class LibraryManager:
    """Manages the story library with CRUD operations."""
    
    def __init__(self, settings_manager):
        self.settings = settings_manager
        self.stories = []
        self.library_path = settings_manager.get_library_path()
        self.last_deleted = None
        self.load()

    def load(self):
        """Load stories from the library file."""
        if self.library_path.exists():
            try:
                with open(self.library_path, 'r', encoding='utf-8') as f:
                    self.stories = json.load(f)
            except Exception as e:
                print(f"Error loading library: {e}")
                self.stories = []

    def save(self):
        """Save stories to the library file."""
        try:
            # Create backup first
            if self.library_path.exists():
                backup_path = self.library_path.with_suffix('.bak')
                self.library_path.rename(backup_path)
            
            with open(self.library_path, 'w', encoding='utf-8') as f:
                json.dump(self.stories, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving library: {e}")

    def add_story(self, story_data):
        """Add or update a story in the library."""
        # Check if story already exists
        existing_index = next((i for i, s in enumerate(self.stories) 
                             if s['id'] == story_data['id']), None)
        
        if existing_index is not None:
            self.stories[existing_index] = story_data
        else:
            self.stories.insert(0, story_data)  # Add to beginning
        
        self.save()

    def delete_story(self, story_id):
        """Delete a story from the library."""
        story = self.get_story(story_id)
        if story:
            self.last_deleted = story.copy()
            self.stories = [s for s in self.stories if s['id'] != story_id]
            self.save()
            return True
        return False

    def get_story(self, story_id):
        """Get a story by ID."""
        return next((s for s in self.stories if s['id'] == story_id), None)

    def search_stories(self, query):
        """Search stories by title or content."""
        if not query:
            return self.stories
        
        query = query.lower()
        return [s for s in self.stories 
                if query in s.get('title', '').lower() or 
                   query in s.get('text', '').lower()]

    def toggle_favorite(self, story_id):
        """Toggle favorite status of a story."""
        story = self.get_story(story_id)
        if story:
            story['favorite'] = not story.get('favorite', False)
            self.add_story(story)
            return story['favorite']
        return False

    def undo_delete(self):
        """Restore the last deleted story."""
        if self.last_deleted:
            self.add_story(self.last_deleted)
            self.last_deleted = None
            return True
        return False

# --- Export Manager ---
class ExportManager:
    """Handles exporting stories to various formats."""
    
    @staticmethod
    def export_as_txt(story_data, file_path):
        """Export story as plain text."""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(f"{story_data['title']}\n")
                f.write("=" * len(story_data['title']) + "\n\n")
                f.write(story_data['text'])
                f.write(f"\n\nGenerated: {story_data.get('timestamp', 'Unknown')}")
        except Exception as e:
            raise Exception(f"Failed to export TXT: {e}")

    @staticmethod
    def export_as_html(story_data, file_path):
        """Export story as HTML."""
        try:
            html_template = """<!DOCTYPE html>
<html lang="{language}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: 'Georgia', 'Times New Roman', serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 40px 20px;
            line-height: 1.8;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            color: #333;
        }}
        .container {{
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #6366f1;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        .story-text {{
            font-size: 1.1em;
            white-space: pre-wrap;
            margin-bottom: 30px;
        }}
        .metadata {{
            border-top: 1px solid #eee;
            padding-top: 20px;
            font-size: 0.9em;
            color: #666;
            text-align: center;
        }}
        @media print {{
            body {{ background: white; }}
            .container {{ box-shadow: none; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{title}</h1>
        <div class="story-text">{text}</div>
        <div class="metadata">
            Generated: {timestamp}<br>
            Theme: {theme} | Language: {language}
        </div>
    </div>
</body>
</html>"""

            formatted_html = html_template.format(
                title=story_data.get('title', 'Untitled Story'),
                text=story_data.get('text', ''),
                language=story_data.get('language', 'en'),
                theme=story_data.get('theme', 'Unknown'),
                timestamp=story_data.get('timestamp', 'Unknown')
            )

            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(formatted_html)
        except Exception as e:
            raise Exception(f"Failed to export HTML: {e}")

    @staticmethod
    def export_as_pdf(story_data, file_path):
        """Export story as PDF."""
        if not REPORTLAB_AVAILABLE:
            raise Exception("PDF export requires reportlab library")
        
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.lib.units import inch
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.colors import HexColor

            doc = SimpleDocTemplate(file_path, pagesize=letter, topMargin=1*inch)
            styles = getSampleStyleSheet()
            
            # Custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Title'],
                fontSize=24,
                textColor=HexColor('#6366f1'),
                spaceAfter=30,
                alignment=1  # Center
            )
            
            story_style = ParagraphStyle(
                'CustomStory',
                parent=styles['Normal'],
                fontSize=12,
                leading=18,
                spaceAfter=12
            )

            # Build PDF content
            story_content = []
            
            # Title
            title = Paragraph(story_data.get('title', 'Untitled Story'), title_style)
            story_content.append(title)
            story_content.append(Spacer(1, 20))
            
            # Story text
            text_paragraphs = story_data.get('text', '').split('\n\n')
            for para in text_paragraphs:
                if para.strip():
                    p = Paragraph(para.strip(), story_style)
                    story_content.append(p)
                    story_content.append(Spacer(1, 12))
            
            # Metadata
            metadata_style = ParagraphStyle(
                'Metadata',
                parent=styles['Normal'],
                fontSize=10,
                textColor=HexColor('#666666'),
                alignment=1  # Center
            )
            
            story_content.append(Spacer(1, 30))
            metadata_text = f"Generated: {story_data.get('timestamp', 'Unknown')}<br/>Theme: {story_data.get('theme', 'Unknown')}"
            metadata = Paragraph(metadata_text, metadata_style)
            story_content.append(metadata)
            
            doc.build(story_content)
        except Exception as e:
            raise Exception(f"Failed to export PDF: {e}")

    @staticmethod
    def export_as_markdown(story_data, file_path):
        """Export story as Markdown."""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(f"# {story_data.get('title', 'Untitled Story')}\n\n")
                f.write(f"{story_data.get('text', '')}\n\n")
                f.write("---\n\n")
                f.write(f"**Generated:** {story_data.get('timestamp', 'Unknown')}  \n")
                f.write(f"**Theme:** {story_data.get('theme', 'Unknown')}  \n")
                f.write(f"**Language:** {story_data.get('language', 'en')}  \n")
                if story_data.get('tags'):
                    f.write(f"**Tags:** {', '.join(story_data['tags'])}  \n")
        except Exception as e:
            raise Exception(f"Failed to export Markdown: {e}")

# --- UI Components ---

class StoryCard(customtkinter.CTkFrame):
    """A card widget for displaying story information in the library."""
    
    def __init__(self, parent, story_data, on_select, on_favorite, on_delete, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.story_data = story_data
        self.on_select = on_select
        self.on_favorite = on_favorite
        self.on_delete = on_delete
        self.is_selected = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the card UI elements."""
        self.grid_columnconfigure(1, weight=1)
        
        # Favorite button
        fav_text = "⭐" if self.story_data.get('favorite', False) else "☆"
        self.fav_button = customtkinter.CTkButton(
            self, text=fav_text, width=30, height=30,
            command=self.toggle_favorite
        )
        self.fav_button.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="n")
        
        # Content frame
        content_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        content_frame.grid(row=0, column=1, padx=5, pady=10, sticky="ew")
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        self.title_label = customtkinter.CTkLabel(
            content_frame, 
            text=self.story_data.get('title', 'Untitled'),
            font=customtkinter.CTkFont(size=16, weight="bold"),
            anchor="w"
        )
        self.title_label.grid(row=0, column=0, sticky="ew", padx=5)
        
        # Metadata
        try:
            date = datetime.datetime.fromisoformat(self.story_data['timestamp']).strftime('%Y-%m-%d %H:%M')
        except:
            date = "Unknown date"
            
        metadata = f"{date} • {self.story_data.get('theme', 'Unknown theme')}"
        self.meta_label = customtkinter.CTkLabel(
            content_frame,
            text=metadata,
            font=customtkinter.CTkFont(size=12),
            text_color="gray60",
            anchor="w"
        )
        self.meta_label.grid(row=1, column=0, sticky="ew", padx=5)
        
        # Delete button
        self.delete_button = customtkinter.CTkButton(
            self, text="×", width=30, height=30,
            fg_color="red", hover_color="darkred",
            command=self.delete_story
        )
        self.delete_button.grid(row=0, column=2, padx=(5, 10), pady=10, sticky="n")
        
        # Bind click events
        self.bind("<Button-1>", self.on_card_click)
        content_frame.bind("<Button-1>", self.on_card_click)
        self.title_label.bind("<Button-1>", self.on_card_click)
        self.meta_label.bind("<Button-1>", self.on_card_click)
    
    def on_card_click(self, event):
        """Handle card click for selection."""
        self.on_select(self.story_data['id'])
    
    def toggle_favorite(self):
        """Toggle favorite status."""
        new_status = self.on_favorite(self.story_data['id'])
        self.fav_button.configure(text="⭐" if new_status else "☆")
    
    def delete_story(self):
        """Delete this story."""
        self.on_delete(self.story_data['id'])
    
    def set_selected(self, selected):
        """Update visual state for selection."""
        self.is_selected = selected
        if selected:
            self.configure(border_width=2, border_color="#6366f1")
        else:
            self.configure(border_width=0)

class LibraryPanel(customtkinter.CTkFrame):
    """The library panel showing all stories."""
    
    def __init__(self, parent, app_controller, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app_controller
        self.story_cards = []
        self.selected_story_id = None
        self.setup_ui()
        self.refresh_library()
    
    def setup_ui(self):
        """Setup the library panel UI."""
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title = customtkinter.CTkLabel(
            self, text=self.app.locale.get('library'),
            font=customtkinter.CTkFont(size=24, weight="bold")
        )
        title.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Search bar
        self.search_var = customtkinter.StringVar()
        self.search_var.trace_add('write', self.on_search_change)
        
        search_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        search_frame.grid_columnconfigure(0, weight=1)
        
        self.search_entry = customtkinter.CTkEntry(
            search_frame,
            placeholder_text=self.app.locale.get('search_placeholder'),
            textvariable=self.search_var
        )
        self.search_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Sort dropdown
        self.sort_var = customtkinter.StringVar(value="Date (Newest)")
        self.sort_combo = customtkinter.CTkComboBox(
            search_frame,
            values=["Date (Newest)", "Date (Oldest)", "Title (A-Z)", "Title (Z-A)", "Favorites"],
            variable=self.sort_var,
            command=self.refresh_library,
            width=150
        )
        self.sort_combo.grid(row=0, column=1)
        
        # Scrollable frame for stories
        self.scroll_frame = customtkinter.CTkScrollableFrame(self, label_text="")
        self.scroll_frame.grid(row=2, column=0, padx=20, pady=(10, 20), sticky="nsew")
        self.scroll_frame.grid_columnconfigure(0, weight=1)
        
        # Empty state
        self.empty_label = customtkinter.CTkLabel(
            self.scroll_frame,
            text=self.app.locale.get('library_empty'),
            font=customtkinter.CTkFont(size=14),
            text_color="gray60"
        )
    
    def on_search_change(self, *args):
        """Handle search input changes."""
        self.refresh_library()
    
    def refresh_library(self, *args):
        """Refresh the library display."""
        # Clear existing cards
        for card in self.story_cards:
            card.destroy()
        self.story_cards.clear()
        
        # Get filtered and sorted stories
        search_query = self.search_var.get()
        stories = self.app.library.search_stories(search_query)
        
        # Sort stories
        sort_by = self.sort_var.get()
        if "Date" in sort_by:
            stories.sort(key=lambda s: s.get('timestamp', ''), reverse=("Newest" in sort_by))
        elif "Title" in sort_by:
            stories.sort(key=lambda s: s.get('title', '').lower(), reverse=("Z-A" in sort_by))
        elif sort_by == "Favorites":
            stories = [s for s in stories if s.get('favorite', False)]
            stories.sort(key=lambda s: s.get('timestamp', ''), reverse=True)
        
        # Show empty state or stories
        if not stories:
            self.empty_label.grid(row=0, column=0, pady=50)
        else:
            self.empty_label.grid_remove()
            
            for i, story in enumerate(stories):
                card = StoryCard(
                    self.scroll_frame,
                    story,
                    on_select=self.select_story,
                    on_favorite=self.toggle_favorite,
                    on_delete=self.delete_story
                )
                card.grid(row=i, column=0, padx=10, pady=5, sticky="ew")
                self.story_cards.append(card)
                
                if story['id'] == self.selected_story_id:
                    card.set_selected(True)
    
    def select_story(self, story_id):
        """Select a story and notify the app."""
        self.selected_story_id = story_id
        self.app.load_story(story_id)
        self.refresh_library()
    
    def toggle_favorite(self, story_id):
        """Toggle favorite status of a story."""
        return self.app.library.toggle_favorite(story_id)
    
    def delete_story(self, story_id):
        """Delete a story after confirmation."""
        story = self.app.library.get_story(story_id)
        if story:
            dialog = customtkinter.CTkInputDialog(
                text=f"Delete '{story['title']}'?\nType 'DELETE' to confirm:",
                title="Confirm Delete"
            )
            confirmation = dialog.get_input()
            if confirmation == "DELETE":
                self.app.library.delete_story(story_id)
                if story_id == self.selected_story_id:
                    self.selected_story_id = None
                    self.app.new_story()
                self.refresh_library()
                self.app.show_status("Story deleted successfully")
    
    def update_language(self):
        """Update UI text for language changes."""
        self.search_entry.configure(placeholder_text=self.app.locale.get('search_placeholder'))
        self.refresh_library()

class CreatorPanel(customtkinter.CTkFrame):
    """The story creation and preview panel."""
    
    def __init__(self, parent, app_controller, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app_controller
        self.current_story = None
        self.generation_thread = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the creator panel UI."""
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Form section
        self.setup_form()
        
        # Preview section
        self.setup_preview()
    
    def setup_form(self):
        """Setup the story creation form."""
        form_frame = customtkinter.CTkFrame(self)
        form_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_columnconfigure(3, weight=1)
        
        # Title
        title = customtkinter.CTkLabel(
            form_frame,
            text=self.app.locale.get('new_story'),
            font=customtkinter.CTkFont(size=24, weight="bold")
        )
        title.grid(row=0, column=0, columnspan=4, padx=20, pady=20, sticky="w")
        
        # Form fields
        row = 1
        
        # Topic and Name (same row)
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('topic_label')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.topic_var = customtkinter.StringVar()
        self.topic_entry = customtkinter.CTkEntry(form_frame, textvariable=self.topic_var)
        self.topic_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('name_label')).grid(
            row=row, column=2, padx=20, pady=10, sticky="w"
        )
        self.name_var = customtkinter.StringVar()
        self.name_entry = customtkinter.CTkEntry(form_frame, textvariable=self.name_var)
        self.name_entry.grid(row=row, column=3, padx=10, pady=10, sticky="ew")
        
        row += 1
        
        # Age and Language
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('age_label')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.age_var = customtkinter.StringVar(value="5")
        self.age_entry = customtkinter.CTkEntry(form_frame, textvariable=self.age_var)
        self.age_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('language_label')).grid(
            row=row, column=2, padx=20, pady=10, sticky="w"
        )
        self.language_var = customtkinter.StringVar(value="en")
        self.language_combo = customtkinter.CTkComboBox(
            form_frame, 
            values=["en", "fr"],
            variable=self.language_var,
            command=self.update_themes
        )
        self.language_combo.grid(row=row, column=3, padx=10, pady=10, sticky="ew")
        
        row += 1
        
        # Tone and Theme
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('tone_label')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.tone_var = customtkinter.StringVar(value="Gentle")
        self.tone_combo = customtkinter.CTkComboBox(
            form_frame,
            values=["Gentle", "Adventurous", "Funny", "Calm", "Brave"],
            variable=self.tone_var
        )
        self.tone_combo.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        
        customtkinter.CTkLabel(form_frame, text=self.app.locale.get('theme_label')).grid(
            row=row, column=2, padx=20, pady=10, sticky="w"
        )
        self.theme_var = customtkinter.StringVar()
        self.theme_combo = customtkinter.CTkComboBox(
            form_frame,
            values=[],
            variable=self.theme_var
        )
        self.theme_combo.grid(row=row, column=3, padx=10, pady=10, sticky="ew")
        
        row += 1
        
        # Options
        options_frame = customtkinter.CTkFrame(form_frame, fg_color="transparent")
        options_frame.grid(row=row, column=0, columnspan=4, padx=20, pady=10, sticky="ew")
        
        self.moral_var = customtkinter.BooleanVar(value=True)
        self.moral_check = customtkinter.CTkCheckBox(
            options_frame,
            text=self.app.locale.get('include_moral'),
            variable=self.moral_var
        )
        self.moral_check.pack(side="left", padx=20)
        
        row += 1
        
        # Buttons
        button_frame = customtkinter.CTkFrame(form_frame, fg_color="transparent")
        button_frame.grid(row=row, column=0, columnspan=4, padx=20, pady=20, sticky="e")
        
        self.generate_button = customtkinter.CTkButton(
            button_frame,
            text=self.app.locale.get('generate_story'),
            command=self.generate_story,
            font=customtkinter.CTkFont(size=16, weight="bold"),
            height=40,
            width=150
        )
        self.generate_button.pack(side="right", padx=10)
        
        self.save_button = customtkinter.CTkButton(
            button_frame,
            text=self.app.locale.get('save_story'),
            command=self.save_story,
            height=40,
            width=120,
            state="disabled"
        )
        self.save_button.pack(side="right")
        
        # Initialize themes
        self.update_themes()
    
    def setup_preview(self):
        """Setup the story preview area."""
        preview_frame = customtkinter.CTkFrame(self)
        preview_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        preview_frame.grid_rowconfigure(1, weight=1)
        preview_frame.grid_columnconfigure(0, weight=1)
        
        # Preview header
        header_frame = customtkinter.CTkFrame(preview_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=20)
        header_frame.grid_columnconfigure(0, weight=1)
        
        self.preview_title = customtkinter.CTkLabel(
            header_frame,
            text=self.app.locale.get('preview'),
            font=customtkinter.CTkFont(size=20, weight="bold")
        )
        self.preview_title.grid(row=0, column=0, sticky="w")
        
        # Export buttons
        export_frame = customtkinter.CTkFrame(header_frame, fg_color="transparent")
        export_frame.grid(row=0, column=1, sticky="e")
        
        self.export_txt_btn = customtkinter.CTkButton(
            export_frame, text="TXT", width=60, height=30,
            command=lambda: self.export_story('txt'), state="disabled"
        )
        self.export_txt_btn.pack(side="right", padx=2)
        
        self.export_html_btn = customtkinter.CTkButton(
            export_frame, text="HTML", width=60, height=30,
            command=lambda: self.export_story('html'), state="disabled"
        )
        self.export_html_btn.pack(side="right", padx=2)
        
        if REPORTLAB_AVAILABLE:
            self.export_pdf_btn = customtkinter.CTkButton(
                export_frame, text="PDF", width=60, height=30,
                command=lambda: self.export_story('pdf'), state="disabled"
            )
            self.export_pdf_btn.pack(side="right", padx=2)
        
        self.export_md_btn = customtkinter.CTkButton(
            export_frame, text="MD", width=60, height=30,
            command=lambda: self.export_story('md'), state="disabled"
        )
        self.export_md_btn.pack(side="right", padx=2)
        
        # Story text area
        self.story_text = customtkinter.CTkTextbox(
            preview_frame,
            font=customtkinter.CTkFont(size=14, family="Georgia"),
            wrap="word",
            state="disabled"
        )
        self.story_text.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        
        # Progress bar (initially hidden)
        self.progress_bar = customtkinter.CTkProgressBar(preview_frame)
        
    def update_themes(self, *args):
        """Update available themes based on selected language."""
        language = self.language_var.get()
        themes = self.app.content_engine.get_available_themes(language)
        self.theme_combo.configure(values=themes)
        if themes:
            self.theme_var.set(themes[0])
    
    def get_form_data(self):
        """Get form data as a dictionary."""
        return {
            'topic': self.topic_var.get().strip(),
            'name': self.name_var.get().strip(),
            'age': self.age_var.get().strip(),
            'language': self.language_var.get(),
            'tone': self.tone_var.get(),
            'theme': self.theme_var.get(),
            'include_moral': self.moral_var.get()
        }
    
    def generate_story(self):
        """Generate a new story."""
        form_data = self.get_form_data()
        
        # Validate required fields
        if not form_data['topic'] or not form_data['name']:
            self.app.show_status("Please fill in Topic and Name fields", error=True)
            return
        
        # Disable generate button and show progress
        self.generate_button.configure(state="disabled", text="Generating...")
        self.progress_bar.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.progress_bar.start()
        
        # Generate story in background thread
        self.generation_thread = threading.Thread(
            target=self._generate_story_thread,
            args=(form_data,),
            daemon=True
        )
        self.generation_thread.start()
    
    def _generate_story_thread(self, form_data):
        """Generate story in background thread."""
        try:
            story_data = self.app.content_engine.generate_story(form_data)
            # Update UI on main thread
            self.after(0, self._on_story_generated, story_data)
        except Exception as e:
            self.after(0, self._on_generation_error, str(e))
    
    def _on_story_generated(self, story_data):
        """Handle successful story generation."""
        self.progress_bar.stop()
        self.progress_bar.grid_remove()
        self.generate_button.configure(state="normal", text=self.app.locale.get('generate_story'))
        
        if 'error' in story_data:
            self.app.show_status(f"Generation failed: {story_data['error']}", error=True)
            return
        
        self.current_story = story_data
        self.display_story(story_data)
        self.save_button.configure(state="normal")
        self.enable_export_buttons()
        self.app.show_status("Story generated successfully!")
    
    def _on_generation_error(self, error_message):
        """Handle generation error."""
        self.progress_bar.stop()
        self.progress_bar.grid_remove()
        self.generate_button.configure(state="normal", text=self.app.locale.get('generate_story'))
        self.app.show_status(f"Generation failed: {error_message}", error=True)
    
    def display_story(self, story_data):
        """Display story in the preview area."""
        self.story_text.configure(state="normal")
        self.story_text.delete("1.0", "end")
        self.story_text.insert("1.0", story_data.get('text', ''))
        self.story_text.configure(state="disabled")
        
        # Update preview title
        self.preview_title.configure(text=story_data.get('title', 'Preview'))
    
    def save_story(self):
        """Save current story to library."""
        if self.current_story:
            self.app.library.add_story(self.current_story)
            self.app.library_panel.refresh_library()
            self.app.library_panel.select_story(self.current_story['id'])
            self.save_button.configure(state="disabled")
            self.app.show_status("Story saved to library!")
    
    def load_story(self, story_data):
        """Load a story into the form and preview."""
        self.current_story = story_data
        
        # Fill form with story parameters
        params = story_data.get('params', {})
        self.topic_var.set(params.get('topic', ''))
        self.name_var.set(params.get('name', ''))
        self.age_var.set(params.get('age', '5'))
        self.language_var.set(params.get('language', 'en'))
        self.tone_var.set(params.get('tone', 'Gentle'))
        self.theme_var.set(params.get('theme', ''))
        self.moral_var.set(params.get('include_moral', True))
        
        # Update themes for the language
        self.update_themes()
        
        # Display story
        self.display_story(story_data)
        
        # Enable export buttons but disable save (already saved)
        self.enable_export_buttons()
        self.save_button.configure(state="disabled")
    
    def clear_form(self):
        """Clear the form and preview."""
        self.topic_var.set("")
        self.name_var.set("")
        self.age_var.set("5")
        self.language_var.set("en")
        self.tone_var.set("Gentle")
        self.moral_var.set(True)
        self.update_themes()
        
        self.current_story = None
        self.story_text.configure(state="normal")
        self.story_text.delete("1.0", "end")
        self.story_text.configure(state="disabled")
        
        self.preview_title.configure(text=self.app.locale.get('preview'))
        self.save_button.configure(state="disabled")
        self.disable_export_buttons()
    
    def enable_export_buttons(self):
        """Enable all export buttons."""
        self.export_txt_btn.configure(state="normal")
        self.export_html_btn.configure(state="normal")
        self.export_md_btn.configure(state="normal")
        if hasattr(self, 'export_pdf_btn'):
            self.export_pdf_btn.configure(state="normal")
    
    def disable_export_buttons(self):
        """Disable all export buttons."""
        self.export_txt_btn.configure(state="disabled")
        self.export_html_btn.configure(state="disabled")
        self.export_md_btn.configure(state="disabled")
        if hasattr(self, 'export_pdf_btn'):
            self.export_pdf_btn.configure(state="disabled")
    
    def export_story(self, format_type):
        """Export current story to specified format."""
        if not self.current_story:
            self.app.show_status("No story to export", error=True)
            return
        
        # Create filename
        params = self.current_story.get('params', {})
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_name = "".join(c for c in params.get('name', 'story') if c.isalnum() or c in ' -_').strip()
        safe_topic = "".join(c for c in params.get('topic', 'adventure') if c.isalnum() or c in ' -_').strip()
        filename = f"{timestamp}_{safe_name}_{safe_topic}.{format_type}"
        
        # Get save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=f".{format_type}",
            initialdir=self.app.settings.get('export_path'),
            initialfile=filename,
            filetypes=[
                (f"{format_type.upper()} files", f"*.{format_type}"),
                ("All files", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        try:
            # Export using appropriate method
            if format_type == 'txt':
                ExportManager.export_as_txt(self.current_story, file_path)
            elif format_type == 'html':
                ExportManager.export_as_html(self.current_story, file_path)
            elif format_type == 'pdf':
                ExportManager.export_as_pdf(self.current_story, file_path)
            elif format_type == 'md':
                ExportManager.export_as_markdown(self.current_story, file_path)
            
            # Update export path setting
            self.app.settings.set('export_path', str(Path(file_path).parent))
            self.app.settings.save()
            
            self.app.show_status(f"Story exported as {format_type.upper()} successfully!")
            
        except Exception as e:
            self.app.show_status(f"Export failed: {str(e)}", error=True)
    
    def update_language(self):
        """Update UI text for language changes."""
        # This method would update all text elements for localization
        pass

class SettingsDialog(customtkinter.CTkToplevel):
    """Settings dialog window."""
    
    def __init__(self, parent, app_controller):
        super().__init__(parent)
        self.app = app_controller
        self.title("Settings")
        self.geometry("600x500")
        self.resizable(False, False)
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        self.setup_ui()
        self.load_current_settings()
    
    def setup_ui(self):
        """Setup the settings dialog UI."""
        # Main container
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Notebook for tabs
        self.notebook = customtkinter.CTkTabview(self)
        self.notebook.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        # API Settings tab
        self.api_tab = self.notebook.add(self.app.locale.get('api_settings'))
        self.setup_api_tab()
        
        # UI Settings tab
        self.ui_tab = self.notebook.add(self.app.locale.get('ui_settings'))
        self.setup_ui_tab()
        
        # Buttons
        button_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")
        
        cancel_btn = customtkinter.CTkButton(
            button_frame, text=self.app.locale.get('cancel'),
            command=self.cancel_settings
        )
        cancel_btn.pack(side="right", padx=10)
        
        save_btn = customtkinter.CTkButton(
            button_frame, text=self.app.locale.get('save_settings'),
            command=self.save_settings
        )
        save_btn.pack(side="right")
    
    def setup_api_tab(self):
        """Setup the API settings tab."""
        self.api_tab.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # Generation method
        customtkinter.CTkLabel(self.api_tab, text=self.app.locale.get('generation_method')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        
        self.generation_method_var = customtkinter.StringVar()
        methods = ["Offline Templates"]
        if REQUESTS_AVAILABLE:
            methods.extend(["OpenAI API", "Gemini API"])
        
        self.generation_method_combo = customtkinter.CTkComboBox(
            self.api_tab, values=methods, variable=self.generation_method_var
        )
        self.generation_method_combo.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
        
        row += 1
        
        # API Keys section
        customtkinter.CTkLabel(
            self.api_tab, 
            text="API Keys (encrypted and stored locally):",
            font=customtkinter.CTkFont(weight="bold")
        ).grid(row=row, column=0, columnspan=2, padx=20, pady=20, sticky="w")
        
        row += 1
        
        # OpenAI API Key
        customtkinter.CTkLabel(self.api_tab, text=self.app.locale.get('openai_key')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.openai_key_var = customtkinter.StringVar()
        self.openai_key_entry = customtkinter.CTkEntry(
            self.api_tab, textvariable=self.openai_key_var, show="*", width=300
        )
        self.openai_key_entry.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
        
        row += 1
        
        # Claude API Key
        customtkinter.CTkLabel(self.api_tab, text=self.app.locale.get('claude_key')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.claude_key_var = customtkinter.StringVar()
        self.claude_key_entry = customtkinter.CTkEntry(
            self.api_tab, textvariable=self.claude_key_var, show="*", width=300
        )
        self.claude_key_entry.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
        
        row += 1
        
        # Gemini API Key
        customtkinter.CTkLabel(self.api_tab, text=self.app.locale.get('gemini_key')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.gemini_key_var = customtkinter.StringVar()
        self.gemini_key_entry = customtkinter.CTkEntry(
            self.api_tab, textvariable=self.gemini_key_var, show="*", width=300
        )
        self.gemini_key_entry.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
        
        row += 1
        
        # DeepSeek API Key
        customtkinter.CTkLabel(self.api_tab, text=self.app.locale.get('deepseek_key')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.deepseek_key_var = customtkinter.StringVar()
        self.deepseek_key_entry = customtkinter.CTkEntry(
            self.api_tab, textvariable=self.deepseek_key_var, show="*", width=300
        )
        self.deepseek_key_entry.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
    
    def setup_ui_tab(self):
        """Setup the UI settings tab."""
        self.ui_tab.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # Language
        customtkinter.CTkLabel(self.ui_tab, text="Language:").grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.language_var = customtkinter.StringVar()
        self.language_combo = customtkinter.CTkComboBox(
            self.ui_tab, values=["en", "fr"], variable=self.language_var
        )
        self.language_combo.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
        
        row += 1
        
        # Appearance Mode
        customtkinter.CTkLabel(self.ui_tab, text=self.app.locale.get('appearance_mode')).grid(
            row=row, column=0, padx=20, pady=10, sticky="w"
        )
        self.appearance_var = customtkinter.StringVar()
        self.appearance_combo = customtkinter.CTkComboBox(
            self.ui_tab, 
            values=["System", "Light", "Dark"], 
            variable=self.appearance_var,
            command=self.change_appearance
        )
        self.appearance_combo.grid(row=row, column=1, padx=20, pady=10, sticky="ew")
    
    def load_current_settings(self):
        """Load current settings into the dialog."""
        self.generation_method_var.set(self.app.settings.get('generation_method', 'Offline Templates'))
        self.language_var.set(self.app.settings.get('language', 'en'))
        self.appearance_var.set(self.app.settings.get('appearance_mode', 'System'))
        
        # Load API keys
        api_keys = self.app.settings.get('api_keys', {})
        self.openai_key_var.set(api_keys.get('openai', ''))
        self.claude_key_var.set(api_keys.get('claude', ''))
        self.gemini_key_var.set(api_keys.get('gemini', ''))
        self.deepseek_key_var.set(api_keys.get('deepseek', ''))
    
    def change_appearance(self, value):
        """Change appearance mode immediately."""
        customtkinter.set_appearance_mode(value)
    
    def save_settings(self):
        """Save settings and close dialog."""
        # Save all settings
        self.app.settings.set('generation_method', self.generation_method_var.get())
        self.app.settings.set('language', self.language_var.get())
        self.app.settings.set('appearance_mode', self.appearance_var.get())
        
        # Save API keys
        api_keys = {
            'openai': self.openai_key_var.get(),
            'claude': self.claude_key_var.get(),
            'gemini': self.gemini_key_var.get(),
            'deepseek': self.deepseek_key_var.get()
        }
        self.app.settings.set('api_keys', api_keys)
        
        # Save to file
        self.app.settings.save()
        
        # Update locale if language changed
        if self.language_var.get() != self.app.locale.current_language:
            self.app.locale.set_language(self.language_var.get())
        
        self.app.show_status("Settings saved successfully!")
        self.destroy()
    
    def cancel_settings(self):
        """Cancel settings changes and close dialog."""
        # Restore original appearance mode
        customtkinter.set_appearance_mode(self.app.settings.get('appearance_mode', 'System'))
        self.destroy()

class AboutDialog(customtkinter.CTkToplevel):
    """About dialog window."""
    
    def __init__(self, parent, app_controller):
        super().__init__(parent)
        self.app = app_controller
        self.title("About")
        self.geometry("400x300")
        self.resizable(False, False)
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the about dialog UI."""
        # App icon/title
        title_label = customtkinter.CTkLabel(
            self, 
            text=APP_NAME,
            font=customtkinter.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        version_label = customtkinter.CTkLabel(
            self, 
            text=VERSION,
            font=customtkinter.CTkFont(size=14)
        )
        version_label.pack(pady=5)
        
        # Description
        desc_text = "A modern desktop application for creating personalized bedtime stories using AI and templates."
        desc_label = customtkinter.CTkLabel(
            self,
            text=desc_text,
            wraplength=350,
            justify="center"
        )
        desc_label.pack(pady=20, padx=20)
        
        # Author
        author_label = customtkinter.CTkLabel(
            self,
            text=f"Created by {AUTHOR}",
            font=customtkinter.CTkFont(size=12)
        )
        author_label.pack(pady=10)
        
        # Contact
        contact_label = customtkinter.CTkLabel(
            self,
            text=CONTACT_EMAIL,
            font=customtkinter.CTkFont(size=12),
            text_color="#6366f1",
            cursor="hand2"
        )
        contact_label.pack(pady=5)
        contact_label.bind("<Button-1>", lambda e: webbrowser.open(f"mailto:{CONTACT_EMAIL}"))
        
        # Copyright
        copyright_label = customtkinter.CTkLabel(
            self,
            text=f"© {COPYRIGHT_YEAR} {AUTHOR}",
            font=customtkinter.CTkFont(size=10),
            text_color="gray60"
        )
        copyright_label.pack(pady=10)
        
        # OK button
        ok_btn = customtkinter.CTkButton(
            self, text="OK", width=100, command=self.destroy
        )
        ok_btn.pack(pady=20)

# --- Main Application ---

class ModernBedtimeStoryMakerApp(customtkinter.CTk):
    """Main application class."""
    
    def __init__(self):
        super().__init__()
        
        # Initialize core components
        self.settings = SettingsManager()
        self.locale = LocaleManager(self.settings.get('language', 'en'))
        self.content_engine = ContentEngine(self.settings)
        self.library = LibraryManager(self.settings)
        
        # Setup window
        self.setup_window()
        self.setup_ui()
        
        # Register for language changes
        self.locale.register_observer(self.update_language)
        
        # Set appearance mode
        customtkinter.set_appearance_mode(self.settings.get('appearance_mode', 'System'))
        
        # Setup window close protocol
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Start with a new story
        self.new_story()
        
        # Show first run dialog if needed
        if self.settings.get('first_run', True):
            self.after(500, self.show_first_run_dialog)
    
    def setup_window(self):
        """Setup main window properties."""
        self.title(self.locale.get('app_title'))
        self.geometry(self.settings.get('window_geometry', '1200x800'))
        self.minsize(900, 600)
        
        # Set window icon if available
        try:
            if platform.system() == "Windows":
                self.iconbitmap(default="icon.ico")
        except:
            pass  # Icon file not found, continue without it
    
    def setup_ui(self):
        """Setup the main UI layout."""
        # Configure grid
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        
        # Create main panels
        self.library_panel = LibraryPanel(self, self)
        self.library_panel.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="nsew")
        
        self.creator_panel = CreatorPanel(self, self)
        self.creator_panel.grid(row=0, column=1, padx=(10, 20), pady=20, sticky="nsew")
        
        # Status bar
        self.status_frame = customtkinter.CTkFrame(self, height=30, fg_color="transparent")
        self.status_frame.grid(row=1, column=0, columnspan=2, sticky="ew", padx=20, pady=(0, 10))
        self.status_frame.grid_columnconfigure(0, weight=1)
        
        self.status_label = customtkinter.CTkLabel(
            self.status_frame,
            text="Ready",
            font=customtkinter.CTkFont(size=12),
            anchor="w"
        )
        self.status_label.grid(row=0, column=0, sticky="w", padx=10)
        
        # Menu buttons in status bar
        menu_frame = customtkinter.CTkFrame(self.status_frame, fg_color="transparent")
        menu_frame.grid(row=0, column=1, sticky="e", padx=10)
        
        self.new_btn = customtkinter.CTkButton(
            menu_frame, text=self.locale.get('new_story'),
            width=100, height=25, command=self.new_story
        )
        self.new_btn.pack(side="right", padx=2)
        
        self.settings_btn = customtkinter.CTkButton(
            menu_frame, text=self.locale.get('settings'),
            width=80, height=25, command=self.show_settings
        )
        self.settings_btn.pack(side="right", padx=2)
        
        self.about_btn = customtkinter.CTkButton(
            menu_frame, text=self.locale.get('about'),
            width=60, height=25, command=self.show_about
        )
        self.about_btn.pack(side="right", padx=2)
    
    def show_first_run_dialog(self):
        """Show first run welcome dialog."""
        dialog = customtkinter.CTkToplevel(self)
        dialog.title("Welcome!")
        dialog.geometry("500x300")
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()
        
        # Center the dialog
        dialog.geometry(f"+{self.winfo_rootx() + 100}+{self.winfo_rooty() + 100}")
        
        # Content
        title = customtkinter.CTkLabel(
            dialog,
            text="Welcome to Modern Bedtime Story Maker!",
            font=customtkinter.CTkFont(size=20, weight="bold")
        )
        title.pack(pady=20)
        
        description = """This app helps you create wonderful bedtime stories for children.

🌟 Fill in the story details in the form
📖 Click 'Generate Story' to create a unique tale
💾 Save your favorites to the library
📤 Export stories in multiple formats

Get started by entering a topic and character name!"""
        
        desc_label = customtkinter.CTkLabel(
            dialog,
            text=description,
            font=customtkinter.CTkFont(size=14),
            justify="left"
        )
        desc_label.pack(pady=20, padx=30)
        
        # Don't show again checkbox
        show_again_var = customtkinter.BooleanVar(value=False)
        checkbox = customtkinter.CTkCheckBox(
            dialog,
            text="Don't show this welcome message again",
            variable=show_again_var
        )
        checkbox.pack(pady=10)
        
        # OK button
        def close_dialog():
            if show_again_var.get():
                self.settings.set('first_run', False)
                self.settings.save()
            dialog.destroy()
        
        ok_btn = customtkinter.CTkButton(
            dialog, text="Get Started!", command=close_dialog,
            width=120, height=40
        )
        ok_btn.pack(pady=20)
    
    def update_language(self):
        """Update UI for language changes."""
        self.title(self.locale.get('app_title'))
        self.new_btn.configure(text=self.locale.get('new_story'))
        self.settings_btn.configure(text=self.locale.get('settings'))
        self.about_btn.configure(text=self.locale.get('about'))
        
        # Update panels
        if hasattr(self, 'library_panel'):
            self.library_panel.update_language()
        if hasattr(self, 'creator_panel'):
            self.creator_panel.update_language()
    
    def new_story(self):
        """Start creating a new story."""
        self.creator_panel.clear_form()
        self.library_panel.selected_story_id = None
        self.library_panel.refresh_library()
        self.show_status("Ready to create a new story")
    
    def load_story(self, story_id):
        """Load a story from the library."""
        story_data = self.library.get_story(story_id)
        if story_data:
            self.creator_panel.load_story(story_data)
            self.show_status(f"Loaded: {story_data.get('title', 'Untitled')}")
    
    def show_settings(self):
        """Show the settings dialog."""
        SettingsDialog(self, self)
    
    def show_about(self):
        """Show the about dialog."""
        AboutDialog(self, self)
    
    def show_status(self, message, error=False):
        """Show a status message."""
        if error:
            self.status_label.configure(text=f"❌ {message}", text_color="#ef476f")
            self.after(5000, lambda: self.status_label.configure(text="Ready", text_color=None))
        else:
            self.status_label.configure(text=f"✅ {message}", text_color="#2ec4b6")
            self.after(3000, lambda: self.status_label.configure(text="Ready", text_color=None))
    
    def on_closing(self):
        """Handle application closing."""
        # Save window geometry
        self.settings.set('window_geometry', self.geometry())
        self.settings.save()
        
        # Stop any running threads
        if hasattr(self.creator_panel, 'generation_thread') and self.creator_panel.generation_thread:
            if self.creator_panel.generation_thread.is_alive():
                # Give threads a moment to finish
                self.after(100, self.quit)
                return
        
        self.quit()

# --- Main Entry Point ---

def main():
    """Main entry point for the application."""
    try:
        app = ModernBedtimeStoryMakerApp()
        app.mainloop()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    except Exception as e:
        print(f"Fatal error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()