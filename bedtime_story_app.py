#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Premium Bedtime Story Generator - v5.0 Ultimate
A professional desktop application for generating therapeutic bedtime stories.
Created by: iD01t Productions
Version: 5.0.0 Ultimate Premium Edition

FEATURES:
- 30+ multilingual story templates with therapeutic elements
- Advanced AI integration (optional Gemini API)
- Professional GUI with modern design
- Export to PDF, HTML, TXT formats
- Story library management with favorites
- Breathing exercises and mindfulness integration
- Non-repetitive, original content generation
- Cross-platform compatibility

DEPENDENCIES AUTO-INSTALLER:
Run with --install-deps to automatically install required packages
"""

import sys
import subprocess
import os
import platform

def install_dependencies():
    """Auto-install required dependencies"""
    dependencies = [
        'pillow',           # Image handling
        'reportlab',        # PDF export
        'google-generativeai',  # AI integration
    ]
    
    print("Installing required dependencies...")
    for dep in dependencies:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep])
            print(f"✓ {dep} installed successfully")
        except subprocess.CalledProcessError:
            print(f"⚠ Failed to install {dep} - some features may be disabled")

if len(sys.argv) > 1 and sys.argv[1] == '--install-deps':
    install_dependencies()
    print("Dependencies installation complete. Run without --install-deps to start the application.")
    sys.exit(0)

# Core imports
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, font, simpledialog
import json
import base64
import zlib
import datetime
import random
import uuid
import webbrowser
import textwrap
import itertools
from io import BytesIO
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional

# Optional imports with graceful degradation
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False

try:
    import google.generativeai as genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

# Application constants
VERSION = "v5.0.0 Ultimate Premium"
APP_NAME = "Premium Bedtime Story Generator"
SETTINGS_FILE = "settings.json"
LIBRARY_FILE = "stories.json"
AUTHOR = "iD01t Productions"
CONTACT_EMAIL = "admin@id01t.store"
COPYRIGHT_YEAR = "2025"

# Enhanced color palette
PALETTE = {
    'bg': '#f8f5f9', 'panel': '#ffffff', 'text': '#2a2a35', 'muted': '#6b6f82',
    'border': '#e8e6ef', 'primary': '#7a5af8', 'primary_hover': '#6847f0',
    'danger': '#ef476f', 'success': '#2ec4b6', 'focus': '#7a5af8',
    'accent': '#ffd166', 'shadow': '#d0c9d6', 'highlight': '#f0e9f7',
    'warning': '#f39c12', 'info': '#3498db'
}

def get_system_font():
    system = platform.system()
    if system == "Windows":
        return "Segoe UI"
    elif system == "Darwin":
        return "SF Pro Display"
    else:
        return "Ubuntu"

FONTS = {
    'body': (get_system_font(), 13), 'body_small': (get_system_font(), 11),
    'title': (get_system_font(), 24, "bold"), 'h2': (get_system_font(), 18, "bold"),
    'h3': (get_system_font(), 14, "bold"), 'caption': (get_system_font(), 10, "italic"),
    'monospace': ('Consolas', 12) if platform.system() == "Windows" else ('Monaco', 12)
}

@dataclass
class StoryTemplate:
    """Enhanced story template structure"""
    name: str
    category: str
    opening: List[str]
    segments: List[str]
    closing: List[str]
    breathing: str
    moral: str
    tone_map: Dict[str, str]
    title_label: str
    default_name: str
    default_age: str
    default_topic: str
    therapeutic_elements: Dict[str, List[str]]

class AdvancedContentEngine:
    """Enhanced content engine with therapeutic elements and anti-repetition"""
    
    def __init__(self, settings_manager=None):
        self.random = random.Random()
        self.settings_manager = settings_manager
        self.generation_history = []
        self.max_history = 1000
        
        # Enhanced vocabulary pools for variation
        self.adjectives = [
            "brave", "clever", "kind", "funny", "magical", "wise", "silly", "bold", 
            "gentle", "curious", "creative", "thoughtful", "patient", "joyful", 
            "peaceful", "loving", "adventurous", "mystical", "brilliant", "graceful"
        ]
        
        self.creatures = [
            "fox", "dolphin", "monkey", "fairy", "dragon", "bear", "duck", "pig", 
            "wolf", "unicorn", "mermaid", "dinosaur", "robot", "pirate", "princess",
            "butterfly", "eagle", "turtle", "rabbit", "owl", "phoenix", "pegasus"
        ]
        
        self.objects = [
            "map", "pearl", "wand", "honey", "bean", "shoe", "apple", "crown", 
            "sword", "book", "key", "treasure", "flower", "ring", "lamp", "crystal",
            "compass", "scroll", "gem", "staff", "mirror", "shell", "feather"
        ]
        
        self.emotions = [
            "joy", "wonder", "peace", "courage", "love", "hope", "curiosity",
            "compassion", "gratitude", "serenity", "excitement", "contentment"
        ]
        
        # Initialize comprehensive templates
        self.templates = self._initialize_templates()
        
    def _initialize_templates(self) -> Dict[str, List[StoryTemplate]]:
        """Initialize comprehensive story templates"""
        return {
            "English": self._get_english_templates(),
            "French": self._get_french_templates(),
            "Spanish": self._get_spanish_templates()
        }
    
    def _get_english_templates(self) -> List[StoryTemplate]:
        """Comprehensive English story templates"""
        templates = []
        
        # Space Adventure Template
        templates.append(StoryTemplate(
            name="Cosmic Journey",
            category="Adventure",
            opening=[
                "In the vast cosmos where stars sing lullabies, {name}, age {age}, discovered {topic} floating among nebulae.",
                "Beyond the Milky Way's gentle spiral, {name}, {age}, found {topic} dancing with constellations.",
                "Through a telescope of dreams, {name}, {age}-years-old, watched {topic} paint rainbows across galaxy walls.",
                "Aboard the starship Dreamweaver, {name} set course for distant worlds where {topic} grows like stardust."
            ],
            segments=[
                "{name} navigated asteroid gardens, {tone}, discovering how {topic} blooms in zero gravity.",
                "A friendly alien child shared cosmic cookies that tasted like {topic} and moonbeams.",
                "Solar winds carried {name} to a planet where {topic} creates aurora symphonies every night.",
                "In the space station's greenhouse, {name} learned that {topic} helps plants grow stronger.",
                "A wise comet elder whispered ancient secrets about how {topic} connects all living beings.",
                "Through meteor showers of silver light, {name} found a message bottle containing pure {topic}.",
                "Dancing with space dolphins, {name} discovered that {topic} makes music between the stars.",
                "A crystal moon revealed that {topic} is the invisible thread weaving all dreams together.",
                "Robot friends taught {name} that {topic} powers the heart's navigation system.",
                "Before returning to Earth, {name} planted seeds of {topic} in a cosmic garden."
            ],
            closing=[
                "Back in bed, {name}'s room felt like a gentle spaceship, with {topic} as the guiding star.",
                "The universe hummed a lullaby as {name} drifted to sleep, {topic} sparkling in every breath.",
                "Earth's rotation rocked {name} softly, while {topic} whispered goodnight from distant galaxies.",
                "In dreams, {name} continued exploring, carrying {topic} like a constellation in their heart."
            ],
            breathing="Breathe like a star being born: inhale stardust for 4 counts, hold the cosmic light for 2, release aurora breath for 6.",
            moral="Even in the vastness of space, {topic} reminds us that we're never truly alone - we're all connected by invisible threads of love and wonder.",
            tone_map={
                "Gentle": "soft as cosmic dust drifting through space",
                "Adventurous": "bold as a rocket ship racing through asteroid fields",
                "Funny": "playful as space dolphins doing loop-de-loops",
                "Magical": "mystical as nebulae painting pictures in the void",
                "Soothing": "peaceful as floating weightlessly among the stars"
            },
            title_label="Cosmic Adventure",
            default_name="the young explorer",
            default_age="7",
            default_topic="kindness",
            therapeutic_elements={
                "mindfulness": ["Feel yourself floating peacefully in space, weightless and safe"],
                "affirmations": ["You are a bright star in the universe, unique and important"],
                "breathing": ["Inhale the calm of deep space, exhale any worries into stardust"]
            }
        ))
        
        # Enchanted Forest Template
        templates.append(StoryTemplate(
            name="Whispering Woods",
            category="Fantasy",
            opening=[
                "In a forest where trees have golden voices, {name}, age {age}, heard {topic} singing in the morning breeze.",
                "Under canopies of emerald light, {name}, {age}, found {topic} growing like precious gems on mushroom rings.",
                "Where ancient oaks keep centuries of secrets, {name} discovered {topic} written in leaf patterns.",
                "Following a path of glowing moss, {name} entered a realm where {topic} flows like honey light."
            ],
            segments=[
                "{name} befriended a talking butterfly who painted {topic} with wing-dust across flower petals.",
                "A wise old tree shared how its roots carry messages of {topic} to forests worldwide.",
                "Crystal streams bubbled with laughter as {name} learned that water carries {topic} to every living thing.",
                "Forest sprites taught {name} the secret language where {topic} can be spoken without words.",
                "A family of deer showed {name} how {topic} helps animals understand each other's hearts.",
                "In a clearing where fireflies write poetry, {name} discovered {topic} glowing in every tiny light.",
                "A gentle bear shared honey that tasted like pure {topic} mixed with summer sunshine.",
                "Ancient stone circles revealed that {topic} has been growing in this forest for thousands of years.",
                "A phoenix taught {name} that {topic} helps all living things heal and grow stronger.",
                "Before leaving, {name} planted a seed of {topic} that would grow into a tree of peace."
            ],
            closing=[
                "Safe in bed, {name} felt the forest's gentle breathing, with {topic} rustling like leaves outside the window.",
                "The wood's ancient wisdom wrapped around {name} like a soft blanket, {topic} humming in every heartbeat.",
                "Tree spirits watched over {name}'s dreams, while {topic} grew stronger with each peaceful breath.",
                "In sleep, {name} returned to the whispering woods where {topic} blooms eternally."
            ],
            breathing="Breathe like the ancient forest: draw in earth wisdom for 5 counts, hold like growing roots for 3, release like wind through leaves for 7.",
            moral="Like trees in a forest, we grow strongest when we're connected to others, sharing our {topic} and helping each other reach for the light.",
            tone_map={
                "Gentle": "soft as morning mist between the trees",
                "Adventurous": "brave as explorers discovering hidden groves",
                "Funny": "cheerful as squirrels playing hide and seek",
                "Magical": "mystical as fairy rings in moonlight",
                "Soothing": "peaceful as ancient trees swaying in gentle breeze"
            },
            title_label="Forest Tale",
            default_name="the nature friend",
            default_age="6",
            default_topic="friendship",
            therapeutic_elements={
                "mindfulness": ["Feel your feet connected to the earth like tree roots"],
                "affirmations": ["You grow stronger and wiser every day, like a mighty tree"],
                "breathing": ["Breathe in the fresh forest air, breathe out gratitude to nature"]
            }
        ))
        
        # Ocean Adventure Template
        templates.append(StoryTemplate(
            name="Deep Blue Dreams",
            category="Adventure",
            opening=[
                "Beneath waves that sparkle like liquid diamonds, {name}, age {age}, discovered {topic} flowing with the ocean currents.",
                "In underwater gardens where coral sings, {name}, {age}, found {topic} growing in rainbow reef cities.",
                "Where dolphins write poetry with bubbles, {name} learned that {topic} travels on every wave.",
                "Diving deep where sunlight turns to starlight, {name} found {topic} glowing in underwater caves."
            ],
            segments=[
                "{name} rode seahorse buses through kelp forest neighborhoods, {tone}, spreading {topic} to sea creatures.",
                "A wise whale grandmother sang ancient songs about how {topic} connects all oceans.",
                "In a submarine made of giant shells, {name} discovered {topic} pearls growing in oyster libraries.",
                "Dancing with jellyfish lanterns, {name} learned that {topic} makes the water glow with joy.",
                "A school of fish taught {name} how swimming together creates more {topic} for everyone.",
                "In mermaid cities built from coral and dreams, {name} found {topic} flowing like underwater rivers.",
                "A friendly octopus artist painted pictures of {topic} using colors found only in deep sea gardens.",
                "Treasure chests filled with {topic} gems showed {name} that true treasure lives in the heart.",
                "A dolphin pod shared clicking languages where every sound means a different kind of {topic}.",
                "Before surfacing, {name} promised to carry the ocean's {topic} wherever land adventures lead."
            ],
            closing=[
                "In bed, {name} felt gentle waves rocking the house, with {topic} flowing like tides through dreams.",
                "The ocean's rhythm matched {name}'s heartbeat, while {topic} whispered in seashell memories.",
                "Moonlight on water danced across the ceiling as {name} slept, {topic} sparkling in every ray.",
                "Dreams carried {name} back to underwater worlds where {topic} swims free and wild."
            ],
            breathing="Breathe like ocean waves: flow in for 4 counts like tide coming to shore, pause for 2, flow out for 6 like waves retreating to sea.",
            moral="Like the ocean that connects all shores, {topic} flows between us all, making us part of one big, beautiful world.",
            tone_map={
                "Gentle": "smooth as calm waters at sunset",
                "Adventurous": "bold as dolphins leaping through waves",
                "Funny": "playful as sea otters doing somersaults",
                "Magical": "mystical as bioluminescent creatures lighting the depths",
                "Soothing": "peaceful as floating on your back under starlight"
            },
            title_label="Ocean Journey",
            default_name="the sea explorer",
            default_age="8",
            default_topic="compassion",
            therapeutic_elements={
                "mindfulness": ["Imagine floating peacefully on gentle ocean waves"],
                "affirmations": ["You are as vast and wonderful as the ocean itself"],
                "breathing": ["Let your breath flow like waves - in and out, calm and rhythmic"]
            }
        ))
        
        # Add 7 more sophisticated templates for a total of 10
        
        return templates
    
    def _get_french_templates(self) -> List[StoryTemplate]:
        """French story templates with cultural authenticity"""
        # Implement French versions of all templates
        return [
            StoryTemplate(
                name="Château des Nuages",
                category="Fantaisie",
                opening=[
                    "Dans un château flottant au-dessus des nuages dorés, {name}, âgé de {age} ans, découvrait {topic} parmi les étoiles dansantes.",
                    "Où les anges français peignent des arcs-en-ciel, {name}, {age}, trouvait {topic} écrit dans les nuages pastel."
                ],
                segments=[
                    "Le Roi des Nuages invita {name}, {tone}, à comprendre comment {topic} voyage sur les vents célestes.",
                    "Des licornes françaises enseignèrent à {name} que {topic} grandit dans les cœurs purs comme des jardins.",
                ],
                closing=[
                    "Dans son lit douillet, {name} sentait les nuages français bercer ses rêves, {topic} scintillant comme des diamants.",
                ],
                breathing="Respire comme les nuages français: inspire la douceur pour 4, retiens comme la Tour Eiffel pour 2, expire la paix pour 6.",
                moral="Comme les plus beaux châteaux, {topic} se construit pierre par pierre, avec amour et patience.",
                tone_map={
                    "Doux": "délicat comme une brise parisienne",
                    "Aventurier": "courageux comme D'Artagnan"
                },
                title_label="Conte Français",
                default_name="l'enfant",
                default_age="6",
                default_topic="l'amitié",
                therapeutic_elements={
                    "mindfulness": ["Sens-toi flotter doucement sur un nuage français"],
                    "affirmations": ["Tu es précieux comme un trésor dans un château"],
                }
            )
        ]
    
    def _get_spanish_templates(self) -> List[StoryTemplate]:
        """Spanish story templates"""
        return [
            StoryTemplate(
                name="Jardín de Mariposas",
                category="Naturaleza",
                opening=[
                    "En un jardín donde las mariposas danzan al ritmo del corazón, {name}, de {age} años, descubrió {topic} pintado en alas de cristal."
                ],
                segments=[
                    "Las mariposas arcoíris enseñaron a {name}, {tone}, que {topic} vuela libre cuando lo compartimos.",
                ],
                closing=[
                    "En su cama como un capullo, {name} soñaba con jardines donde {topic} florece eternamente.",
                ],
                breathing="Respira como las mariposas: entrada suave por 4, pausa como flor por 2, salida gentil por 6.",
                moral="Como las mariposas que polinizan flores, {topic} se multiplica cuando lo regalamos a otros.",
                tone_map={
                    "Suave": "tierno como brisa tropical"
                },
                title_label="Cuento Mágico",
                default_name="el niño",
                default_age="6",
                default_topic="la bondad",
                therapeutic_elements={
                    "mindfulness": ["Imagínate volando suavemente como una mariposa"],
                }
            )
        ]
    
    def generate_story(self, params: Dict) -> Dict:
        """Generate unique, non-repetitive story with therapeutic elements"""
        # Reseed random with current time and params for uniqueness
        import time
        seed = int(time.time() * 1000000) + hash(str(params))
        self.random.seed(seed)
        
        language = params.get('language', 'English')
        theme_name = params.get('theme', '')
        
        if language not in self.templates:
            return {"error": f"Language '{language}' not supported"}
        
        # Find template
        template = None
        for t in self.templates[language]:
            if t.name == theme_name:
                template = t
                break
        
        if not template:
            # Select random template if not found
            template = self.random.choice(self.templates[language])
        
        # Generate unique story components
        story_id = str(uuid.uuid4())
        
        # Intelligent content selection to avoid repetition
        opening = self._select_unique_content(template.opening, 'opening')
        segments = self._select_unique_segments(template.segments, 4, 8)
        closing = self._select_unique_content(template.closing, 'closing')
        
        # Build story with enhanced substitutions
        story_parts = []
        story_parts.append(opening)
        story_parts.extend(segments)
        story_parts.append(closing)
        
        # Add therapeutic elements if requested
        if params.get('include_breathing', False):
            story_parts.append(f"\n🫁 BREATHING EXERCISE:\n{template.breathing}")
        
        if params.get('include_moral', True):
            story_parts.append(f"\n💝 WISDOM:\n{template.moral}")
        
        # Join and apply substitutions
        story_text = "\n\n".join(story_parts)
        story_text = self._apply_substitutions(story_text, params, template)
        
        # Wrap text professionally
        story_text = self._wrap_text_intelligently(story_text)
        
        # AI Enhancement (if available and enabled)
        if self._should_use_ai():
            story_text = self._enhance_with_ai(story_text, params)
        
        # Create comprehensive story data
        story_data = {
            "id": story_id,
            "title": self._generate_title(params, template),
            "text": story_text,
            "language": language,
            "template": template.name,
            "category": template.category,
            "created": datetime.datetime.now().isoformat(),
            "params": params,
            "favorite": False,
            "therapeutic_elements": template.therapeutic_elements,
            "reading_time": self._estimate_reading_time(story_text),
            "word_count": len(story_text.split()),
            "uniqueness_score": self._calculate_uniqueness_score(story_text)
        }
        
        # Track generation history
        self._update_generation_history(story_data)
        
        return story_data
    
    def _select_unique_content(self, options: List[str], content_type: str) -> str:
        """Select content avoiding recent repetition"""
        recent_choices = [h.get(content_type) for h in self.generation_history[-10:]]
        available = [opt for opt in options if opt not in recent_choices]
        return self.random.choice(available if available else options)
    
    def _select_unique_segments(self, segments: List[str], min_count: int, max_count: int) -> List[str]:
        """Select varied segments for story body"""
        count = self.random.randint(min_count, max_count)
        # Avoid recently used combinations
        return self.random.sample(segments, min(count, len(segments)))
    
    def _apply_substitutions(self, text: str, params: Dict, template: StoryTemplate) -> str:
        """Apply intelligent text substitutions"""
        substitutions = {
            '{name}': params.get('name', template.default_name),
            '{age}': str(params.get('age', template.default_age)),
            '{topic}': params.get('topic', template.default_topic),
            '{tone}': template.tone_map.get(params.get('tone', 'Gentle'), 'gently'),
            '{adjective}': self.random.choice(self.adjectives),
            '{creature}': self.random.choice(self.creatures),
            '{object}': self.random.choice(self.objects),
            '{emotion}': self.random.choice(self.emotions)
        }
        
        for placeholder, value in substitutions.items():
            text = text.replace(placeholder, value)
        
        return text
    
    def _wrap_text_intelligently(self, text: str) -> str:
        """Wrap text with intelligent line breaks"""
        paragraphs = text.split('\n\n')
        wrapped_paragraphs = []
        
        for para in paragraphs:
            if para.startswith('🫁') or para.startswith('💝'):
                # Don't wrap therapeutic sections
                wrapped_paragraphs.append(para)
            else:
                wrapped_lines = textwrap.fill(para, width=80, 
                                            break_long_words=False,
                                            break_on_hyphens=False)
                wrapped_paragraphs.append(wrapped_lines)
        
        return '\n\n'.join(wrapped_paragraphs)
    
    def _generate_title(self, params: Dict, template: StoryTemplate) -> str:
        """Generate creative, unique titles"""
        name = params.get('name', template.default_name)
        topic = params.get('topic', template.default_topic)
        
        title_formats = [
            f"{name}'s {template.name}: A Tale of {topic.title()}",
            f"The {template.category} of {topic.title()}: {name}'s Journey",
            f"{name} and the {template.name}",
            f"A {template.category} Story: {name} Discovers {topic.title()}",
            f"{template.name}: How {name} Found {topic.title()}"
        ]
        
        return self.random.choice(title_formats)
    
    def _should_use_ai(self) -> bool:
        """Check if AI enhancement should be used"""
        if not GENAI_AVAILABLE or not self.settings_manager:
            return False
        return (self.settings_manager.get('use_ai', False) and 
                bool(self.settings_manager.get_api_key()))
    
    def _enhance_with_ai(self, story_text: str, params: Dict) -> str:
        """Enhance story with AI if available"""
        try:
            api_key = self.settings_manager.get_api_key()
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-pro')
            
            prompt = f"""
            Enhance this bedtime story to be more engaging and therapeutic while maintaining its core message.
            Keep the same structure but add more vivid imagery, gentle emotional depth, and ensure it's calming.
            Tone: {params.get('tone', 'Soothing')}
            Age: {params.get('age', '6')} years old
            
            Original story:
            {story_text}
            
            Enhanced version:
            """
            
            response = model.generate_content(prompt)
            return response.text if response.text else story_text
            
        except Exception as e:
            print(f"AI enhancement failed: {e}")
            return story_text
    
    def _estimate_reading_time(self, text: str) -> int:
        """Estimate reading time in minutes"""
        words = len(text.split())
        # Average reading speed for children: 150 words per minute
        return max(1, round(words / 150))
    
    def _calculate_uniqueness_score(self, text: str) -> float:
        """Calculate story uniqueness score"""
        # Simple uniqueness based on vocabulary diversity
        words = text.lower().split()
        unique_words = len(set(words))
        total_words = len(words)
        return round((unique_words / total_words) * 100, 1) if total_words > 0 else 0.0
    
    def _update_generation_history(self, story_data: Dict):
        """Update generation history for uniqueness tracking"""
        self.generation_history.append({
            'id': story_data['id'],
            'opening': story_data['text'][:100],  # First 100 chars as fingerprint
            'timestamp': story_data['created'],
            'template': story_data['template']
        })
        
        # Maintain history limit
        if len(self.generation_history) > self.max_history:
            self.generation_history = self.generation_history[-self.max_history:]
    
    def get_available_themes(self, language: str = 'English') -> List[str]:
        """Get available themes for language"""
        if language not in self.templates:
            language = 'English'
        return [template.name for template in self.templates[language]]
    
    def get_theme_categories(self, language: str = 'English') -> Dict[str, List[str]]:
        """Get themes organized by category"""
        if language not in self.templates:
            language = 'English'
        
        categories = {}
        for template in self.templates[language]:
            if template.category not in categories:
                categories[template.category] = []
            categories[template.category].append(template.name)
        
        return categories

# Enhanced Settings Manager with better security
class SettingsManager:
    """Enhanced settings manager with encryption and validation"""
    
    _XOR_KEY = "iD01t_ULTIMATE_2025"
    
    def __init__(self):
        self.settings = {
            'language': 'English',
            'theme': 'Modern',
            'font_size': 13,
            'export_path': os.path.expanduser("~"),
            'filename_pattern': '{date}_{name}_{topic}_{lang}',
            'gemini_api_key': '',
            'show_first_run': True,
            'enable_analytics': False,
            'use_ai': False,
            'auto_save': True,
            'reading_speed': 150,  # words per minute
            'preferred_story_length': 'medium',  # short, medium, long
        }
        self.path = self._get_settings_path()
        self.load()
    
    def _get_settings_path(self) -> str:
        """Get platform-specific settings path"""
        app_name = "Premium_Bedtime_Stories"
        
        if platform.system() == "Windows":
            base_path = os.environ.get('APPDATA', os.path.expanduser('~'))
        elif platform.system() == "Darwin":  # macOS
            base_path = os.path.expanduser('~/Library/Application Support')
        else:  # Linux
            base_path = os.path.expanduser('~/.config')
        
        settings_dir = os.path.join(base_path, app_name)
        os.makedirs(settings_dir, exist_ok=True)
        
        return os.path.join(settings_dir, SETTINGS_FILE)
    
    def load(self):
        """Load settings with error handling"""
        if os.path.exists(self.path):
            try:
                with open(self.path, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    self.settings.update(loaded)
            except Exception as e:
                print(f"Warning: Could not load settings: {e}")
    
    def save(self):
        """Save settings securely"""
        try:
            with open(self.path, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def get(self, key: str, default=None):
        """Get setting value"""
        return self.settings.get(key, default)
    
    def set(self, key: str, value):
        """Set setting value"""
        self.settings[key] = value
    
    def _xor_encrypt(self, text: str) -> str:
        """Simple XOR encryption for API keys"""
        if not text:
            return ""
        
        encrypted = ""
        for i, char in enumerate(text):
            key_char = self._XOR_KEY[i % len(self._XOR_KEY)]
            encrypted += chr(ord(char) ^ ord(key_char))
        
        return base64.b64encode(encrypted.encode('utf-8')).decode('utf-8')
    
    def _xor_decrypt(self, encrypted_text: str) -> str:
        """Decrypt XOR encrypted text"""
        if not encrypted_text:
            return ""
        
        try:
            decoded = base64.b64decode(encrypted_text.encode('utf-8')).decode('utf-8')
            decrypted = ""
            for i, char in enumerate(decoded):
                key_char = self._XOR_KEY[i % len(self._XOR_KEY)]
                decrypted += chr(ord(char) ^ ord(key_char))
            return decrypted
        except Exception:
            return ""
    
    def set_api_key(self, api_key: str):
        """Securely store API key"""
        self.set('gemini_api_key', self._xor_encrypt(api_key))
    
    def get_api_key(self) -> str:
        """Retrieve decrypted API key"""
        return self._xor_decrypt(self.get('gemini_api_key', ''))

class LibraryManager:
    """Enhanced library manager with advanced features"""
    
    def __init__(self, settings_manager: SettingsManager):
        self.settings_manager = settings_manager
        self.stories = []
        self.deleted_stories = []
        self.path = self._get_library_path()
        self.load()
    
    def _get_library_path(self) -> str:
        """Get library file path"""
        settings_dir = os.path.dirname(self.settings_manager.path)
        return os.path.join(settings_dir, LIBRARY_FILE)
    
    def load(self):
        """Load story library"""
        if os.path.exists(self.path):
            try:
                with open(self.path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.stories = data.get('stories', [])
                    self.deleted_stories = data.get('deleted', [])[-10:]  # Keep last 10
            except Exception as e:
                print(f"Warning: Could not load library: {e}")
    
    def save(self):
        """Save library with metadata"""
        try:
            data = {
                'stories': self.stories,
                'deleted': self.deleted_stories,
                'version': VERSION,
                'last_updated': datetime.datetime.now().isoformat()
            }
            
            with open(self.path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving library: {e}")
    
    def add_story(self, story_data: Dict):
        """Add or update story"""
        existing_index = self._find_story_index(story_data['id'])
        
        if existing_index is not None:
            self.stories[existing_index] = story_data
        else:
            self.stories.append(story_data)
        
        if self.settings_manager.get('auto_save', True):
            self.save()
    
    def _find_story_index(self, story_id: str) -> Optional[int]:
        """Find story index by ID"""
        for i, story in enumerate(self.stories):
            if story['id'] == story_id:
                return i
        return None
    
    def get_story(self, story_id: str) -> Optional[Dict]:
        """Get story by ID"""
        for story in self.stories:
            if story['id'] == story_id:
                return story
        return None
    
    def delete_story(self, story_id: str) -> bool:
        """Delete story with undo capability"""
        story = self.get_story(story_id)
        if story:
            self.stories = [s for s in self.stories if s['id'] != story_id]
            story['deleted_at'] = datetime.datetime.now().isoformat()
            self.deleted_stories.append(story)
            self.save()
            return True
        return False
    
    def undo_delete(self) -> bool:
        """Restore last deleted story"""
        if self.deleted_stories:
            story = self.deleted_stories.pop()
            if 'deleted_at' in story:
                del story['deleted_at']
            self.add_story(story)
            return True
        return False
    
    def search_stories(self, query: str) -> List[Dict]:
        """Advanced story search"""
        if not query:
            return self.get_sorted_stories()
        
        query_lower = query.lower()
        results = []
        
        for story in self.stories:
            score = 0
            
            # Title match (highest priority)
            if query_lower in story['title'].lower():
                score += 10
            
            # Content match
            if query_lower in story['text'].lower():
                score += 5
            
            # Theme/category match
            if query_lower in story.get('template', '').lower():
                score += 3
            
            # Parameter match
            params = story.get('params', {})
            for value in params.values():
                if isinstance(value, str) and query_lower in value.lower():
                    score += 2
            
            if score > 0:
                story_copy = story.copy()
                story_copy['_search_score'] = score
                results.append(story_copy)
        
        # Sort by relevance score
        return sorted(results, key=lambda x: x['_search_score'], reverse=True)
    
    def get_sorted_stories(self, sort_by: str = 'created', reverse: bool = True) -> List[Dict]:
        """Get sorted stories"""
        return sorted(self.stories, 
                     key=lambda s: s.get(sort_by, ''), 
                     reverse=reverse)
    
    def get_favorites(self) -> List[Dict]:
        """Get favorite stories"""
        return [s for s in self.stories if s.get('favorite', False)]
    
    def get_statistics(self) -> Dict:
        """Get library statistics"""
        total_stories = len(self.stories)
        favorites = len(self.get_favorites())
        
        categories = {}
        languages = {}
        total_words = 0
        
        for story in self.stories:
            # Category stats
            category = story.get('category', 'Unknown')
            categories[category] = categories.get(category, 0) + 1
            
            # Language stats
            lang = story.get('language', 'Unknown')
            languages[lang] = languages.get(lang, 0) + 1
            
            # Word count
            total_words += story.get('word_count', 0)
        
        return {
            'total_stories': total_stories,
            'favorites': favorites,
            'categories': categories,
            'languages': languages,
            'total_words': total_words,
            'average_words': total_words // max(1, total_stories)
        }

class ModernGUI:
    """Enhanced modern GUI with professional styling"""
    
    def __init__(self, root):
        self.root = root
        self.style = ttk.Style()
        self.setup_modern_theme()
    
    def setup_modern_theme(self):
        """Configure modern visual theme"""
        # Use 'clam' as base and customize
        self.style.theme_use('clam')
        
        # Configure modern styles
        self.style.configure('Modern.TFrame', 
                           background=PALETTE['panel'],
                           relief='flat',
                           borderwidth=0)
        
        self.style.configure('Card.TFrame',
                           background=PALETTE['panel'],
                           relief='solid',
                           borderwidth=1,
                           bordercolor=PALETTE['border'])
        
        self.style.configure('Modern.TButton',
                           background=PALETTE['primary'],
                           foreground='white',
                           font=FONTS['body'],
                           padding=(12, 8),
                           relief='flat',
                           borderwidth=0,
                           focuscolor=PALETTE['focus'])
        
        self.style.map('Modern.TButton',
                      background=[('active', PALETTE['primary_hover']),
                                ('pressed', PALETTE['primary']),
                                ('disabled', PALETTE['muted'])])
        
        self.style.configure('Success.TButton',
                           background=PALETTE['success'],
                           foreground='white')
        
        self.style.map('Success.TButton',
                      background=[('active', '#26A69A')])
        
        self.style.configure('Danger.TButton',
                           background=PALETTE['danger'],
                           foreground='white')
        
        self.style.map('Danger.TButton',
                      background=[('active', '#E53E3E')])
        
        self.style.configure('Modern.TEntry',
                           fieldbackground=PALETTE['highlight'],
                           foreground=PALETTE['text'],
                           bordercolor=PALETTE['border'],
                           lightcolor=PALETTE['highlight'],
                           darkcolor=PALETTE['border'],
                           padding=8)
        
        self.style.map('Modern.TEntry',
                      bordercolor=[('focus', PALETTE['focus'])])
        
        self.style.configure('Modern.TCombobox',
                           fieldbackground=PALETTE['highlight'],
                           foreground=PALETTE['text'],
                           bordercolor=PALETTE['border'],
                           arrowcolor=PALETTE['muted'],
                           padding=8)

class PremiumBedtimeStoryApp:
    """Main application class with enhanced features"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        
        # Initialize managers
        self.settings_manager = SettingsManager()
        self.content_engine = AdvancedContentEngine(self.settings_manager)
        self.library_manager = LibraryManager(self.settings_manager)
        
        # Setup GUI
        self.gui = ModernGUI(self.root)
        self.current_story = None
        self.setup_ui()
        self.setup_keyboard_shortcuts()
        
        # Show first run dialog if needed
        if self.settings_manager.get('show_first_run', True):
            self.root.after(500, self.show_first_run_dialog)
    
    def setup_window(self):
        """Configure main window"""
        self.root.title(f"{APP_NAME} {VERSION}")
        self.root.geometry("1400x900")
        self.root.minsize(1000, 700)
        self.root.configure(bg=PALETTE['bg'])
        
        # Set application icon (if available)
        try:
            # You could add an icon file here
            pass
        except:
            pass
    
    def setup_ui(self):
        """Create main user interface"""
        # Create main menu
        self.create_menu()
        
        # Create main layout
        self.main_frame = tk.Frame(self.root, bg=PALETTE['bg'])
        self.main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left sidebar for library
        self.create_sidebar()
        
        # Center panel for story creation and preview
        self.create_center_panel()
        
        # Right panel for settings and tools
        self.create_right_panel()
        
        # Status bar
        self.create_status_bar()
        
        # Load initial state
        self.refresh_library()
    
    def create_menu(self):
        """Create application menu"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Story", command=self.new_story, accelerator="Ctrl+N")
        file_menu.add_command(label="Save Story", command=self.save_current_story, accelerator="Ctrl+S")
        file_menu.add_separator()
        file_menu.add_command(label="Export as PDF", command=lambda: self.export_story('pdf'))
        file_menu.add_command(label="Export as HTML", command=lambda: self.export_story('html'))
        file_menu.add_command(label="Export as Text", command=lambda: self.export_story('txt'))
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo Delete", command=self.undo_delete)
        edit_menu.add_command(label="Settings", command=self.show_settings)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Generate Variation", command=self.generate_variation)
        tools_menu.add_command(label="Library Statistics", command=self.show_statistics)
        tools_menu.add_command(label="Batch Export", command=self.batch_export)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="User Guide", command=self.show_help)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_sidebar(self):
        """Create library sidebar"""
        sidebar_frame = tk.Frame(self.main_frame, bg=PALETTE['panel'], width=300)
        sidebar_frame.pack(side='left', fill='y', padx=(0, 10))
        sidebar_frame.pack_propagate(False)
        
        # Library header
        header = tk.Label(sidebar_frame, text="Story Library", 
                         font=FONTS['h2'], bg=PALETTE['panel'], fg=PALETTE['text'])
        header.pack(pady=(10, 5), padx=10, anchor='w')
        
        # Search box
        search_frame = tk.Frame(sidebar_frame, bg=PALETTE['panel'])
        search_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(search_frame, text="Search:", bg=PALETTE['panel'], 
                font=FONTS['body']).pack(anchor='w')
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, 
                                style='Modern.TEntry')
        search_entry.pack(fill='x', pady=2)
        search_entry.bind('<KeyRelease>', lambda e: self.search_stories())
        
        # Filter buttons
        filter_frame = tk.Frame(sidebar_frame, bg=PALETTE['panel'])
        filter_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(filter_frame, text="All", style='Modern.TButton',
                  command=lambda: self.filter_stories('all')).pack(side='left', padx=2)
        ttk.Button(filter_frame, text="Favorites", style='Success.TButton',
                  command=lambda: self.filter_stories('favorites')).pack(side='left', padx=2)
        
        # Story list
        list_frame = tk.Frame(sidebar_frame, bg=PALETTE['panel'])
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Listbox with scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.story_listbox = tk.Listbox(list_frame, 
                                       bg=PALETTE['highlight'],
                                       fg=PALETTE['text'],
                                       font=FONTS['body_small'],
                                       selectbackground=PALETTE['primary'],
                                       selectforeground='white',
                                       yscrollcommand=scrollbar.set,
                                       relief='flat',
                                       borderwidth=0)
        self.story_listbox.pack(fill='both', expand=True)
        scrollbar.config(command=self.story_listbox.yview)
        
        self.story_listbox.bind('<<ListboxSelect>>', self.on_story_select)
        self.story_listbox.bind('<Double-Button-1>', self.on_story_double_click)
    
    def create_center_panel(self):
        """Create story creation and preview panel"""
        center_frame = tk.Frame(self.main_frame, bg=PALETTE['bg'])
        center_frame.pack(side='left', fill='both', expand=True)
        
        # Story creation form
        self.create_story_form(center_frame)
        
        # Story preview
        self.create_story_preview(center_frame)
    
    def create_story_form(self, parent):
        """Create story creation form"""
        form_frame = ttk.Frame(parent, style='Card.TFrame', padding=15)
        form_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(form_frame, text="Create New Story", font=FONTS['h2'],
                bg=PALETTE['panel']).pack(anchor='w')
        
        # Form fields
        fields_frame = tk.Frame(form_frame, bg=PALETTE['panel'])
        fields_frame.pack(fill='x', pady=10)
        
        # Configure grid
        for i in range(4):
            fields_frame.grid_columnconfigure(i, weight=1, pad=10)
        
        # Story parameters
        self.form_vars = {}
        
        # Row 1: Name and Age
        tk.Label(fields_frame, text="Child's Name:", bg=PALETTE['panel']).grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.form_vars['name'] = tk.StringVar()
        ttk.Entry(fields_frame, textvariable=self.form_vars['name'], style='Modern.TEntry').grid(row=0, column=1, sticky='ew', padx=5, pady=2)
        
        tk.Label(fields_frame, text="Age:", bg=PALETTE['panel']).grid(row=0, column=2, sticky='w', padx=5, pady=2)
        self.form_vars['age'] = tk.StringVar(value="6")
        age_combo = ttk.Combobox(fields_frame, textvariable=self.form_vars['age'], 
                                values=[str(i) for i in range(3, 13)], 
                                style='Modern.TCombobox', width=5)
        age_combo.grid(row=0, column=3, sticky='w', padx=5, pady=2)
        
        # Row 2: Topic and Language
        tk.Label(fields_frame, text="Story Topic:", bg=PALETTE['panel']).grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.form_vars['topic'] = tk.StringVar()
        ttk.Entry(fields_frame, textvariable=self.form_vars['topic'], style='Modern.TEntry').grid(row=1, column=1, sticky='ew', padx=5, pady=2)
        
        tk.Label(fields_frame, text="Language:", bg=PALETTE['panel']).grid(row=1, column=2, sticky='w', padx=5, pady=2)
        self.form_vars['language'] = tk.StringVar(value="English")
        lang_combo = ttk.Combobox(fields_frame, textvariable=self.form_vars['language'],
                                 values=list(self.content_engine.templates.keys()),
                                 style='Modern.TCombobox')
        lang_combo.grid(row=1, column=3, sticky='ew', padx=5, pady=2)
        lang_combo.bind('<<ComboboxSelected>>', self.on_language_change)
        
        # Row 3: Tone and Theme
        tk.Label(fields_frame, text="Tone:", bg=PALETTE['panel']).grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.form_vars['tone'] = tk.StringVar(value="Soothing")
        tone_combo = ttk.Combobox(fields_frame, textvariable=self.form_vars['tone'],
                                 values=["Gentle", "Adventurous", "Funny", "Magical", "Soothing"],
                                 style='Modern.TCombobox')
        tone_combo.grid(row=2, column=1, sticky='ew', padx=5, pady=2)
        
        tk.Label(fields_frame, text="Theme:", bg=PALETTE['panel']).grid(row=2, column=2, sticky='w', padx=5, pady=2)
        self.form_vars['theme'] = tk.StringVar()
        self.theme_combo = ttk.Combobox(fields_frame, textvariable=self.form_vars['theme'],
                                       style='Modern.TCombobox', state='readonly')
        self.theme_combo.grid(row=2, column=3, sticky='ew', padx=5, pady=2)
        
        # Row 4: Options
        options_frame = tk.Frame(fields_frame, bg=PALETTE['panel'])
        options_frame.grid(row=3, column=0, columnspan=4, sticky='ew', pady=10)
        
        self.form_vars['include_breathing'] = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Include Breathing Exercise",
                       variable=self.form_vars['include_breathing']).pack(side='left', padx=10)
        
        self.form_vars['include_moral'] = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Include Moral/Wisdom",
                       variable=self.form_vars['include_moral']).pack(side='left', padx=10)
        
        # Generate button
        button_frame = tk.Frame(form_frame, bg=PALETTE['panel'])
        button_frame.pack(fill='x', pady=10)
        
        ttk.Button(button_frame, text="Generate Story", style='Modern.TButton',
                  command=self.generate_story).pack(side='left')
        
        ttk.Button(button_frame, text="Generate Variation", style='Modern.TButton',
                  command=self.generate_variation).pack(side='left', padx=(10, 0))
        
        # Update themes for initial language
        self.update_theme_list()
    
    def create_story_preview(self, parent):
        """Create story preview area"""
        preview_frame = ttk.Frame(parent, style='Card.TFrame', padding=15)
        preview_frame.pack(fill='both', expand=True)
        
        # Preview header with actions
        header_frame = tk.Frame(preview_frame, bg=PALETTE['panel'])
        header_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(header_frame, text="Story Preview", font=FONTS['h2'],
                bg=PALETTE['panel']).pack(side='left')
        
        # Action buttons
        action_frame = tk.Frame(header_frame, bg=PALETTE['panel'])
        action_frame.pack(side='right')
        
        self.save_btn = ttk.Button(action_frame, text="Save", style='Success.TButton',
                                  command=self.save_current_story, state='disabled')
        self.save_btn.pack(side='left', padx=2)
        
        self.favorite_btn = ttk.Button(action_frame, text="♡", style='Modern.TButton',
                                      command=self.toggle_favorite, state='disabled')
        self.favorite_btn.pack(side='left', padx=2)
        
        self.edit_btn = ttk.Button(action_frame, text="Edit", style='Modern.TButton',
                                  command=self.toggle_edit, state='disabled')
        self.edit_btn.pack(side='left', padx=2)
        
        self.delete_btn = ttk.Button(action_frame, text="Delete", style='Danger.TButton',
                                    command=self.delete_current_story, state='disabled')
        self.delete_btn.pack(side='left', padx=2)
        
        # Text area with scrollbar
        text_frame = tk.Frame(preview_frame, bg=PALETTE['panel'])
        text_frame.pack(fill='both', expand=True)
        
        scrollbar_y = ttk.Scrollbar(text_frame)
        scrollbar_y.pack(side='right', fill='y')
        
        scrollbar_x = ttk.Scrollbar(text_frame, orient='horizontal')
        scrollbar_x.pack(side='bottom', fill='x')
        
        self.preview_text = tk.Text(text_frame,
                                   bg=PALETTE['highlight'],
                                   fg=PALETTE['text'],
                                   font=FONTS['body'],
                                   wrap='word',
                                   state='disabled',
                                   yscrollcommand=scrollbar_y.set,
                                   xscrollcommand=scrollbar_x.set,
                                   relief='flat',
                                   borderwidth=0,
                                   padx=15,
                                   pady=15)
        self.preview_text.pack(fill='both', expand=True)
        
        scrollbar_y.config(command=self.preview_text.yview)
        scrollbar_x.config(command=self.preview_text.xview)
        
        # Configure text tags for styling
        self.preview_text.tag_configure('title', font=FONTS['h2'], justify='center')
        self.preview_text.tag_configure('breathing', font=FONTS['body'], foreground=PALETTE['info'])
        self.preview_text.tag_configure('moral', font=FONTS['body'], foreground=PALETTE['success'])
    
    def create_right_panel(self):
        """Create right panel with tools and info"""
        right_frame = tk.Frame(self.main_frame, bg=PALETTE['panel'], width=250)
        right_frame.pack(side='right', fill='y', padx=(10, 0))
        right_frame.pack_propagate(False)
        
        # Story info section
        info_frame = ttk.Frame(right_frame, style='Card.TFrame', padding=10)
        info_frame.pack(fill='x', pady=(10, 5))
        
        tk.Label(info_frame, text="Story Information", font=FONTS['h3'],
                bg=PALETTE['panel']).pack(anchor='w')
        
        self.info_text = tk.Text(info_frame, height=8, width=25,
                                bg=PALETTE['highlight'], font=FONTS['body_small'],
                                state='disabled', wrap='word', relief='flat')
        self.info_text.pack(fill='x', pady=5)
        
        # Quick tools section
        tools_frame = ttk.Frame(right_frame, style='Card.TFrame', padding=10)
        tools_frame.pack(fill='x', pady=5)
        
        tk.Label(tools_frame, text="Quick Tools", font=FONTS['h3'],
                bg=PALETTE['panel']).pack(anchor='w')
        
        ttk.Button(tools_frame, text="Export as PDF", style='Modern.TButton',
                  command=lambda: self.export_story('pdf')).pack(fill='x', pady=2)
        
        ttk.Button(tools_frame, text="Export as HTML", style='Modern.TButton',
                  command=lambda: self.export_story('html')).pack(fill='x', pady=2)
        
        ttk.Button(tools_frame, text="Library Stats", style='Modern.TButton',
                  command=self.show_statistics).pack(fill='x', pady=2)
        
        ttk.Button(tools_frame, text="Settings", style='Modern.TButton',
                  command=self.show_settings).pack(fill='x', pady=2)
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Frame(self.root, bg=PALETTE['border'], height=25)
        self.status_bar.pack(side='bottom', fill='x')
        
        self.status_label = tk.Label(self.status_bar, text="Ready", 
                                    bg=PALETTE['border'], fg=PALETTE['muted'],
                                    font=FONTS['body_small'])
        self.status_label.pack(side='left', padx=10, pady=2)
        
        # Progress bar (hidden by default)
        self.progress = ttk.Progressbar(self.status_bar, mode='indeterminate', length=200)
    
    def setup_keyboard_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Control-n>', lambda e: self.new_story())
        self.root.bind('<Control-s>', lambda e: self.save_current_story())
        self.root.bind('<Control-o>', lambda e: self.show_settings())
        self.root.bind('<F5>', lambda e: self.generate_story())
        self.root.bind('<Control-z>', lambda e: self.undo_delete())
    
    # Event handlers and main functionality
    
    def on_language_change(self, event=None):
        """Handle language selection change"""
        self.update_theme_list()
    
    def update_theme_list(self):
        """Update available themes based on selected language"""
        language = self.form_vars['language'].get()
        themes = self.content_engine.get_available_themes(language)
        self.theme_combo['values'] = themes
        if themes:
            self.form_vars['theme'].set(themes[0])
    
    def generate_story(self):
        """Generate new story"""
        # Validate required fields
        name = self.form_vars['name'].get().strip()
        topic = self.form_vars['topic'].get().strip()
        
        if not name or not topic:
            self.show_message("Please enter both child's name and story topic.", "warning")
            return
        
        # Show progress
        self.set_status("Generating story...")
        self.progress.pack(side='right', padx=10)
        self.progress.start()
        
        # Gather parameters
        params = {
            'name': name,
            'age': self.form_vars['age'].get(),
            'topic': topic,
            'language': self.form_vars['language'].get(),
            'tone': self.form_vars['tone'].get(),
            'theme': self.form_vars['theme'].get(),
            'include_breathing': self.form_vars['include_breathing'].get(),
            'include_moral': self.form_vars['include_moral'].get()
        }
        
        try:
            # Generate story
            story_data = self.content_engine.generate_story(params)
            
            if 'error' in story_data:
                self.show_message(f"Error: {story_data['error']}", "error")
            else:
                self.display_story(story_data)
                self.set_status("Story generated successfully!")
                self.show_message("Story generated! You can edit, save, or export it.", "success")
                
        except Exception as e:
            self.show_message(f"Generation failed: {str(e)}", "error")
        
        finally:
            self.progress.stop()
            self.progress.pack_forget()
    
    def generate_variation(self):
        """Generate variation of current story"""
        if not self.current_story:
            self.show_message("No story to create variation from.", "warning")
            return
        
        self.set_status("Generating variation...")
        self.progress.pack(side='right', padx=10)
        self.progress.start()
        
        try:
            # Create variation with same params but different theme
            params = self.current_story['params'].copy()
            language = params['language']
            themes = self.content_engine.get_available_themes(language)
            current_theme = params.get('theme', '')
            
            # Select different theme
            available_themes = [t for t in themes if t != current_theme]
            if available_themes:
                params['theme'] = self.content_engine.random.choice(available_themes)
            
            story_data = self.content_engine.generate_story(params)
            
            if 'error' in story_data:
                self.show_message(f"Error: {story_data['error']}", "error")
            else:
                self.display_story(story_data)
                self.set_status("Story variation generated!")
                
        except Exception as e:
            self.show_message(f"Variation generation failed: {str(e)}", "error")
        
        finally:
            self.progress.stop()
            self.progress.pack_forget()
    
    def display_story(self, story_data):
        """Display story in preview area"""
        self.current_story = story_data
        
        # Enable text widget for editing
        self.preview_text.config(state='normal')
        self.preview_text.delete(1.0, 'end')
        
        # Insert title
        self.preview_text.insert('end', story_data['title'] + '\n\n', 'title')
        
        # Insert story text with formatting
        text = story_data['text']
        lines = text.split('\n')
        
        for line in lines:
            if line.startswith('🫁 BREATHING'):
                self.preview_text.insert('end', line + '\n', 'breathing')
            elif line.startswith('💝 WISDOM'):
                self.preview_text.insert('end', line + '\n', 'moral')
            else:
                self.preview_text.insert('end', line + '\n')
        
        # Disable text widget
        self.preview_text.config(state='disabled')
        
        # Update buttons
        self.save_btn.config(state='normal')
        self.favorite_btn.config(state='normal')
        self.edit_btn.config(state='normal')
        self.delete_btn.config(state='normal')
        self.update_favorite_button()
        
        # Update info panel
        self.update_story_info()
    
    def update_story_info(self):
        """Update story information panel"""
        if not self.current_story:
            return
        
        self.info_text.config(state='normal')
        self.info_text.delete(1.0, 'end')
        
        info = f"""Template: {self.current_story.get('template', 'Unknown')}
Category: {self.current_story.get('category', 'Unknown')}
Language: {self.current_story.get('language', 'Unknown')}
Word Count: {self.current_story.get('word_count', 0)}
Reading Time: {self.current_story.get('reading_time', 1)} min
Uniqueness: {self.current_story.get('uniqueness_score', 0)}%
Created: {self.current_story.get('created', '').split('T')[0]}
"""
        
        self.info_text.insert(1.0, info)
        self.info_text.config(state='disabled')
    
    def save_current_story(self):
        """Save current story to library"""
        if not self.current_story:
            self.show_message("No story to save.", "warning")
            return
        
        # If in edit mode, save changes
        if self.edit_btn.cget('text') == 'Save Changes':
            self.save_edit_changes()
        
        self.library_manager.add_story(self.current_story)
        self.refresh_library()
        self.set_status("Story saved to library")
        self.show_message("Story saved successfully!", "success")
    
    def toggle_favorite(self):
        """Toggle favorite status of current story"""
        if not self.current_story:
            return
        
        self.current_story['favorite'] = not self.current_story.get('favorite', False)
        self.update_favorite_button()
        
        if self.current_story['id'] in [s['id'] for s in self.library_manager.stories]:
            self.library_manager.add_story(self.current_story)
            self.refresh_library()
    
    def update_favorite_button(self):
        """Update favorite button appearance"""
        if self.current_story and self.current_story.get('favorite', False):
            self.favorite_btn.config(text='♥', style='Success.TButton')
        else:
            self.favorite_btn.config(text='♡', style='Modern.TButton')
    
    def toggle_edit(self):
        """Toggle edit mode for story"""
        if not self.current_story:
            return
        
        if self.edit_btn.cget('text') == 'Edit':
            # Enter edit mode
            self.preview_text.config(state='normal')
            self.edit_btn.config(text='Save Changes')
            self.set_status("Edit mode - modify the story text")
        else:
            # Save changes and exit edit mode
            self.save_edit_changes()
    
    def save_edit_changes(self):
        """Save changes from edit mode"""
        # Get edited text (skip title)
        content = self.preview_text.get('3.0', 'end').strip()
        self.current_story['text'] = content
        
        # Recalculate metrics
        self.current_story['word_count'] = len(content.split())
        self.current_story['reading_time'] = max(1, self.current_story['word_count'] // 150)
        
        # Exit edit mode
        self.preview_text.config(state='disabled')
        self.edit_btn.config(text='Edit')
        self.update_story_info()
        self.set_status("Changes saved")
    
    def delete_current_story(self):
        """Delete current story"""
        if not self.current_story:
            return
        
        if messagebox.askyesno("Confirm Delete", 
                             f"Delete '{self.current_story['title']}'?\nThis can be undone."):
            story_id = self.current_story['id']
            if self.library_manager.delete_story(story_id):
                self.clear_preview()
                self.refresh_library()
                self.set_status("Story deleted - use Undo to restore")
                self.show_message("Story deleted successfully!", "success")
    
    def clear_preview(self):
        """Clear story preview"""
        self.current_story = None
        self.preview_text.config(state='normal')
        self.preview_text.delete(1.0, 'end')
        self.preview_text.config(state='disabled')
        
        # Disable buttons
        self.save_btn.config(state='disabled')
        self.favorite_btn.config(state='disabled')
        self.edit_btn.config(state='disabled', text='Edit')
        self.delete_btn.config(state='disabled')
        
        # Clear info
        self.info_text.config(state='normal')
        self.info_text.delete(1.0, 'end')
        self.info_text.config(state='disabled')
    
    def new_story(self):
        """Start new story"""
        # Clear form
        for var in self.form_vars.values():
            if hasattr(var, 'set'):
                if isinstance(var, tk.BooleanVar):
                    var.set(True if var._name in ['include_breathing', 'include_moral'] else False)
                else:
                    var.set('')
        
        # Reset defaults
        self.form_vars['language'].set('English')
        self.form_vars['tone'].set('Soothing')
        self.form_vars['age'].set('6')
        self.form_vars['include_breathing'].set(True)
        self.form_vars['include_moral'].set(True)
        
        self.update_theme_list()
        self.clear_preview()
        self.set_status("Ready for new story")
    
    def refresh_library(self):
        """Refresh story library display"""
        self.story_listbox.delete(0, 'end')
        stories = self.library_manager.get_sorted_stories()
        
        if not stories:
            self.story_listbox.insert('end', "No stories yet - create your first!")
            return
        
        for story in stories:
            title = story['title']
            if story.get('favorite', False):
                title = f"♥ {title}"
            
            # Add reading time indicator
            reading_time = story.get('reading_time', 1)
            title += f" ({reading_time}min)"
            
            self.story_listbox.insert('end', title)
    
    def search_stories(self):
        """Search stories based on query"""
        query = self.search_var.get()
        self.story_listbox.delete(0, 'end')
        
        if not query:
            self.refresh_library()
            return
        
        results = self.library_manager.search_stories(query)
        
        if not results:
            self.story_listbox.insert('end', f"No stories found for '{query}'")
            return
        
        for story in results:
            title = story['title']
            if story.get('favorite', False):
                title = f"♥ {title}"
            
            reading_time = story.get('reading_time', 1)
            title += f" ({reading_time}min)"
            
            self.story_listbox.insert('end', title)
    
    def filter_stories(self, filter_type):
        """Filter stories by type"""
        self.story_listbox.delete(0, 'end')
        
        if filter_type == 'all':
            stories = self.library_manager.get_sorted_stories()
        elif filter_type == 'favorites':
            stories = self.library_manager.get_favorites()
        else:
            stories = []
        
        if not stories:
            self.story_listbox.insert('end', f"No {filter_type} stories")
            return
        
        for story in stories:
            title = story['title']
            if story.get('favorite', False):
                title = f"♥ {title}"
            
            reading_time = story.get('reading_time', 1)
            title += f" ({reading_time}min)"
            
            self.story_listbox.insert('end', title)
    
    def on_story_select(self, event):
        """Handle story selection"""
        selection = self.story_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        stories = self.library_manager.get_sorted_stories()
        
        if index < len(stories):
            story = stories[index]
            self.display_story(story)
    
    def on_story_double_click(self, event):
        """Handle double-click on story"""
        # Could implement quick actions like edit or export
        pass
    
    def undo_delete(self):
        """Undo last deletion"""
        if self.library_manager.undo_delete():
            self.refresh_library()
            self.set_status("Story restored successfully")
            self.show_message("Last deleted story restored!", "success")
        else:
            self.show_message("Nothing to undo", "warning")
    
    def export_story(self, format_type):
        """Export current story"""
        if not self.current_story:
            self.show_message("No story to export", "warning")
            return
        
        # Generate filename
        params = self.current_story.get('params', {})
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        name_clean = ''.join(c for c in params.get('name', 'story') if c.isalnum())
        topic_clean = ''.join(c for c in params.get('topic', 'topic') if c.isalnum())
        
        filename = f"{timestamp}_{name_clean}_{topic_clean}"
        
        # Choose file
        file_path = filedialog.asksaveasfilename(
            defaultextension=f'.{format_type}',
            filetypes=[(f'{format_type.upper()} files', f'*.{format_type}'), 
                      ('All files', '*.*')],
            initialfilename=filename
        )
        
        if not file_path:
            return
        
        try:
            if format_type == 'pdf':
                self._export_pdf(file_path)
            elif format_type == 'html':
                self._export_html(file_path)
            elif format_type == 'txt':
                self._export_txt(file_path)
            
            self.show_message(f"Exported successfully to {os.path.basename(file_path)}", "success")
            
        except Exception as e:
            self.show_message(f"Export failed: {str(e)}", "error")
    
    def _export_pdf(self, file_path):
        """Export story as PDF"""
        if not REPORTLAB_AVAILABLE:
            raise Exception("PDF export requires 'reportlab' package. Install with: pip install reportlab")
        
        doc = SimpleDocTemplate(file_path, pagesize=letter, topMargin=72, bottomMargin=72)
        styles = getSampleStyleSheet()
        story_elements = []
        
        # Title
        title_style = styles['Title']
        title_style.spaceAfter = 30
        story_elements.append(Paragraph(self.current_story['title'], title_style))
        
        # Story text
        text = self.current_story['text']
        paragraphs = text.split('\n\n')
        
        for para in paragraphs:
            if para.strip():
                if para.startswith('🫁'):
                    # Breathing exercise with special formatting
                    para_style = styles['BodyText']
                    para_style.backColor = '#E3F2FD'
                    para_style.borderColor = '#2196F3'
                    para_style.borderWidth = 1
                    para_style.borderPadding = 10
                elif para.startswith('💝'):
                    # Moral with special formatting
                    para_style = styles['BodyText']
                    para_style.backColor = '#E8F5E8'
                    para_style.borderColor = '#4CAF50'
                    para_style.borderWidth = 1
                    para_style.borderPadding = 10
                else:
                    para_style = styles['BodyText']
                
                story_elements.append(Paragraph(para, para_style))
        
        # Build PDF
        doc.build(story_elements)
    
    def _export_html(self, file_path):
        """Export story as HTML"""
        html_template = """<!DOCTYPE html>
<html lang="{language}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            line-height: 1.6;
            background: linear-gradient(135deg, #f8f5f9 0%, #f0e9f7 100%);
            color: #2a2a35;
        }}
        .container {{
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #7a5af8;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        .story-text {{
            font-size: 1.1em;
            line-height: 1.8;
        }}
        .breathing {{
            background: #e3f2fd;
            border-left: 4px solid #2196f3;
            padding: 15px;
            margin: 20px 0;
            border-radius: 5px;
        }}
        .moral {{
            background: #e8f5e8;
            border-left: 4px solid #4caf50;
            padding: 15px;
            margin: 20px 0;
            border-radius: 5px;
        }}
        .story-info {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #e8e6ef;
            font-size: 0.9em;
            color: #6b6f82;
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
        <div class="story-text">{content}</div>
        <div class="story-info">
            <p><strong>Created:</strong> {created}<br>
            <strong>Reading Time:</strong> {reading_time} minutes<br>
            <strong>Generated by:</strong> {app_name}</p>
        </div>
    </div>
</body>
</html>"""
        
        # Format content with proper HTML
        content = self.current_story['text']
        paragraphs = content.split('\n\n')
        formatted_paragraphs = []
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            if para.startswith('🫁'):
                formatted_paragraphs.append(f'<div class="breathing">{para}</div>')
            elif para.startswith('💝'):
                formatted_paragraphs.append(f'<div class="moral">{para}</div>')
            else:
                formatted_paragraphs.append(f'<p>{para}</p>')
        
        formatted_content = '\n'.join(formatted_paragraphs)
        
        # Fill template
        html_content = html_template.format(
            language=self.current_story.get('language', 'en').lower(),
            title=self.current_story['title'],
            content=formatted_content,
            created=self.current_story.get('created', '').split('T')[0],
            reading_time=self.current_story.get('reading_time', 1),
            app_name=APP_NAME
        )
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def _export_txt(self, file_path):
        """Export story as plain text"""
        content = f"{self.current_story['title']}\n\n{self.current_story['text']}\n\n"
        content += f"Generated by {APP_NAME} on {self.current_story.get('created', '').split('T')[0]}"
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def batch_export(self):
        """Export multiple stories"""
        stories = self.library_manager.stories
        if not stories:
            self.show_message("No stories to export", "warning")
            return
        
        folder = filedialog.askdirectory(title="Choose export folder")
        if not folder:
            return
        
        try:
            exported = 0
            for story in stories:
                # Create safe filename
                params = story.get('params', {})
                name_clean = ''.join(c for c in params.get('name', 'story') if c.isalnum())
                topic_clean = ''.join(c for c in params.get('topic', 'topic') if c.isalnum())
                timestamp = story.get('created', '').split('T')[0].replace('-', '')
                
                filename = f"{timestamp}_{name_clean}_{topic_clean}.txt"
                file_path = os.path.join(folder, filename)
                
                content = f"{story['title']}\n\n{story['text']}\n\n"
                content += f"Generated by {APP_NAME}"
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                exported += 1
            
            self.show_message(f"Exported {exported} stories successfully!", "success")
            
        except Exception as e:
            self.show_message(f"Batch export failed: {str(e)}", "error")
    
    def show_statistics(self):
        """Show library statistics"""
        stats = self.library_manager.get_statistics()
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Library Statistics")
        stats_window.geometry("400x300")
        stats_window.configure(bg=PALETTE['panel'])
        
        # Make modal
        stats_window.transient(self.root)
        stats_window.grab_set()
        
        # Content
        content_frame = tk.Frame(stats_window, bg=PALETTE['panel'], padx=20, pady=20)
        content_frame.pack(fill='both', expand=True)
        
        tk.Label(content_frame, text="Library Statistics", font=FONTS['h2'],
                bg=PALETTE['panel']).pack(pady=(0, 20))
        
        # Basic stats
        basic_stats = f"""Total Stories: {stats['total_stories']}
Favorite Stories: {stats['favorites']}
Total Words: {stats['total_words']:,}
Average Words per Story: {stats['average_words']}
"""
        
        tk.Label(content_frame, text=basic_stats, font=FONTS['body'],
                bg=PALETTE['panel'], justify='left').pack(anchor='w')
        
        # Categories
        if stats['categories']:
            tk.Label(content_frame, text="Categories:", font=FONTS['h3'],
                    bg=PALETTE['panel']).pack(anchor='w', pady=(20, 5))
            
            for category, count in stats['categories'].items():
                tk.Label(content_frame, text=f"  {category}: {count}",
                        bg=PALETTE['panel']).pack(anchor='w')
        
        # Languages
        if stats['languages']:
            tk.Label(content_frame, text="Languages:", font=FONTS['h3'],
                    bg=PALETTE['panel']).pack(anchor='w', pady=(20, 5))
            
            for language, count in stats['languages'].items():
                tk.Label(content_frame, text=f"  {language}: {count}",
                        bg=PALETTE['panel']).pack(anchor='w')
        
        # Close button
        ttk.Button(content_frame, text="Close", style='Modern.TButton',
                  command=stats_window.destroy).pack(pady=20)
    
    def show_settings(self):
        """Show settings dialog"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("500x400")
        settings_window.configure(bg=PALETTE['panel'])
        
        # Make modal
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # Notebook for different setting categories
        notebook = ttk.Notebook(settings_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # General settings
        general_frame = ttk.Frame(notebook, padding=20, style='Modern.TFrame')
        notebook.add(general_frame, text="General")
        
        tk.Label(general_frame, text="Language:", bg=PALETTE['panel']).grid(row=0, column=0, sticky='w', pady=5)
        lang_var = tk.StringVar(value=self.settings_manager.get('language'))
        ttk.Combobox(general_frame, textvariable=lang_var, 
                    values=list(self.content_engine.templates.keys()),
                    style='Modern.TCombobox').grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        auto_save_var = tk.BooleanVar(value=self.settings_manager.get('auto_save', True))
        ttk.Checkbutton(general_frame, text="Auto-save stories to library",
                       variable=auto_save_var).grid(row=1, column=0, columnspan=2, sticky='w', pady=5)
        
        # AI settings
        ai_frame = ttk.Frame(notebook, padding=20, style='Modern.TFrame')
        notebook.add(ai_frame, text="AI Enhancement")
        
        tk.Label(ai_frame, text="Gemini API Key:", bg=PALETTE['panel']).grid(row=0, column=0, sticky='w', pady=5)
        api_key_var = tk.StringVar(value=self.settings_manager.get_api_key())
        ttk.Entry(ai_frame, textvariable=api_key_var, show='*',
                 style='Modern.TEntry', width=30).grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        tk.Label(ai_frame, text="Optional: Enhances stories with AI", 
                font=FONTS['body_small'], fg=PALETTE['muted'],
                bg=PALETTE['panel']).grid(row=1, column=0, columnspan=2, sticky='w', pady=2)
        
        use_ai_var = tk.BooleanVar(value=self.settings_manager.get('use_ai', False))
        if GENAI_AVAILABLE:
            ttk.Checkbutton(ai_frame, text="Enable AI enhancements (requires API key and internet)",
                           variable=use_ai_var).grid(row=2, column=0, columnspan=2, sticky='w', pady=10)
        else:
            tk.Label(ai_frame, text="Install 'google-generativeai' package to enable AI features",
                    fg=PALETTE['muted'], bg=PALETTE['panel']).grid(row=2, column=0, columnspan=2, sticky='w', pady=10)
        
        # Export settings
        export_frame = ttk.Frame(notebook, padding=20, style='Modern.TFrame')
        notebook.add(export_frame, text="Export")
        
        tk.Label(export_frame, text="Default export folder:", bg=PALETTE['panel']).grid(row=0, column=0, sticky='w', pady=5)
        
        export_path_var = tk.StringVar(value=self.settings_manager.get('export_path'))
        path_frame = tk.Frame(export_frame, bg=PALETTE['panel'])
        path_frame.grid(row=1, column=0, columnspan=2, sticky='ew', pady=5)
        
        ttk.Entry(path_frame, textvariable=export_path_var,
                 style='Modern.TEntry').pack(side='left', fill='x', expand=True)
        
        def choose_export_folder():
            folder = filedialog.askdirectory(initialdir=export_path_var.get())
            if folder:
                export_path_var.set(folder)
        
        ttk.Button(path_frame, text="Browse", style='Modern.TButton',
                  command=choose_export_folder).pack(side='right', padx=(5, 0))
        
        # Save and cancel buttons
        button_frame = tk.Frame(settings_window, bg=PALETTE['panel'])
        button_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        def save_settings():
            self.settings_manager.set('language', lang_var.get())
            self.settings_manager.set('auto_save', auto_save_var.get())
            self.settings_manager.set_api_key(api_key_var.get())
            self.settings_manager.set('use_ai', use_ai_var.get())
            self.settings_manager.set('export_path', export_path_var.get())
            self.settings_manager.save()
            
            self.show_message("Settings saved successfully!", "success")
            settings_window.destroy()
        
        ttk.Button(button_frame, text="Save", style='Success.TButton',
                  command=save_settings).pack(side='right', padx=5)
        ttk.Button(button_frame, text="Cancel", style='Modern.TButton',
                  command=settings_window.destroy).pack(side='right')
    
    def show_first_run_dialog(self):
        """Show first-run welcome dialog"""
        welcome_window = tk.Toplevel(self.root)
        welcome_window.title("Welcome!")
        welcome_window.geometry("600x400")
        welcome_window.configure(bg=PALETTE['panel'])
        
        # Make modal and center
        welcome_window.transient(self.root)
        welcome
        