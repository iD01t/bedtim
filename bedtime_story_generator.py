"""
Advanced Bedtime Story Generator Module
Created by: iD01t Productions
Version: 2.0
Purpose: Generate intelligent, therapeutic bedtime stories for children with breathing exercises and moral lessons
"""

import random
import json
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class StoryTemplate:
    """Data class for story template structure"""
    name: str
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

class BedtimeStoryGenerator:
    """Advanced bedtime story generator with therapeutic elements"""
    
    def __init__(self):
        self.languages = ["English", "French", "Spanish", "German", "Italian", "Portuguese"]
        self.story_templates = self._initialize_story_templates()
        self.therapeutic_elements = self._initialize_therapeutic_elements()
        self.character_traits = self._initialize_character_traits()
        self.wisdom_phrases = self._initialize_wisdom_phrases()
        
    def _initialize_story_templates(self) -> Dict[str, List[StoryTemplate]]:
        """Initialize expanded story templates for multiple languages"""
        templates = {
            "English": self._get_english_templates(),
            "French": self._get_french_templates(),
            "Spanish": self._get_spanish_templates(),
            "German": self._get_german_templates(),
            "Italian": self._get_italian_templates(),
            "Portuguese": self._get_portuguese_templates()
        }
        return templates
    
    def _get_english_templates(self) -> List[StoryTemplate]:
        """Comprehensive English story templates"""
        return [
            # Original + Enhanced Templates
            StoryTemplate(
                name="Space Adventure",
                opening=[
                    "In the vast cosmos, {name}, age {age}, imagined {topic} among the stars.",
                    "High above the clouds, {name}, {age}, dreamed of {topic} while flying through space.",
                    "With twinkling starlight, {name}, {age}-years-old, drifted into thoughts of {topic} and galaxies.",
                    "Beyond the Milky Way, {name}, age {age}, discovered {topic} in a constellation of dreams.",
                    "Through a telescope of wonder, {name}, {age}, gazed at {topic} dancing across nebulae."
                ],
                segments=[
                    "{name} boarded a rocket ship, {tone}, and blasted off toward {topic} with a gleaming heart.",
                    "Along the Milky Way, {name} met an alien friend who whispered about {topic} and cosmic secrets.",
                    "A comet tail lit the path as {name}, {tone}, discovered a lesson about {topic} among the stars.",
                    "Every planet breathed slowly, and with each orbit, {topic} seemed closer and kinder to {name}.",
                    "A cluster of shooting stars guided {name} to where {topic} shimmered, revealing a small lesson.",
                    "Through asteroid fields, {name} sailed {tone}, learning how {topic} connects all living things.",
                    "A space station welcomed {name} with lights that spelled out messages about {topic}.",
                    "Solar winds carried {name} {tone} toward a moon where {topic} glowed like ancient wisdom.",
                    "Between Jupiter's rings, {name} found crystals that hummed melodies about {topic}.",
                    "A friendly robot companion shared stories of how {topic} brings peace across the universe."
                ],
                closing=[
                    "Back home, {name}'s bed felt like a spaceship; {topic} became a soft constellation to dream on.",
                    "Feeling safe, {name} let the universe rock them to sleep. {topic} turned into a quiet starry friend.",
                    "The moon smiled at {name}, and {topic} fell asleep too, letting the silence mend heart and mind.",
                    "Earth's gentle rotation carried {name} into dreams where {topic} sparkled eternally.",
                    "In cosmic slumber, {name} dreamed of {topic} as a bridge between all worlds."
                ],
                breathing="Breathe in through the nose for 3, hold for 2, breathe out slowly for 4. Repeat softly three times.",
                moral="Even big ideas feel light when we breathe calmly and listen to our heart.",
                tone_map={
                    "Gentle": "very gently, like a warm breeze",
                    "Adventurous": "with courage and curiosity", 
                    "Funny": "with small surprises and giggles",
                    "Magical": "in a world full of sparkling wonders",
                    "Soothing": "with deep comfort and calm"
                },
                title_label="Bedtime Story",
                default_name="the child",
                default_age="6",
                default_topic="a gentle idea"
            ),
            
            # New Advanced Templates
            StoryTemplate(
                name="Dreamcatcher Valley",
                opening=[
                    "In a valley where dreams take shape, {name}, age {age}, watched {topic} float like morning mist.",
                    "Between sleeping mountains, {name}, {age}, discovered {topic} woven into dreamcatcher webs.",
                    "Where night meets day, {name}, {age}-years-old, found {topic} dancing in twilight colors."
                ],
                segments=[
                    "{name} climbed a ladder of moonbeams, {tone}, reaching toward {topic} in cloud castles.",
                    "Dream weavers showed {name} how {topic} connects every sleeping soul in the valley.",
                    "A wise owl, {tone}, taught {name} that {topic} grows stronger when shared with others.",
                    "Through fields of sleeping flowers, {name} learned how {topic} heals both day and night.",
                    "Star shepherds guided {name} to understand that {topic} lives in every kind thought."
                ],
                closing=[
                    "In {name}'s dreams, the valley lived on, with {topic} as a gentle guardian of sleep.",
                    "Safe in bed, {name} felt the dreamcatchers protecting all thoughts of {topic}.",
                    "The valley's song continued in {name}'s heart, where {topic} bloomed like eternal spring."
                ],
                breathing="Breathe like the sleeping mountains: in for 4, pause like dawn for 2, out like evening breeze for 6.",
                moral="Dreams shared with kindness become real magic in the world.",
                tone_map={
                    "Gentle": "soft as whispered lullabies",
                    "Adventurous": "bold as mountain climbers",
                    "Funny": "playful as giggling streams",
                    "Magical": "mystical as ancient wisdom",
                    "Soothing": "peaceful as sleeping valleys"
                },
                title_label="Dream Journey",
                default_name="the dreamer",
                default_age="7",
                default_topic="kindness"
            ),
            
            StoryTemplate(
                name="Crystal Cave Academy",
                opening=[
                    "Deep beneath the earth, {name}, age {age}, discovered a school where {topic} grows like crystals.",
                    "In caves that sing with mineral music, {name}, {age}, learned about {topic} from crystal teachers.",
                    "Where underground rivers flow, {name}, {age}-years-old, found {topic} glowing in living stones."
                ],
                segments=[
                    "Professor Amethyst taught {name}, {tone}, that {topic} has many beautiful forms.",
                    "In the Quartz Classroom, {name} discovered how {topic} reflects light into rainbows.",
                    "The Crystal Choir sang songs that helped {name} understand {topic} more deeply.",
                    "Through gemstone gardens, {name} walked {tone}, learning how {topic} grows with patience.",
                    "The Diamond Library contained books where {topic} sparkled on every page."
                ],
                closing=[
                    "Graduating from the academy, {name} carried {topic} like a precious gem in their heart.",
                    "In dreams, {name} returned to study more about {topic} with their crystal friends.",
                    "The cave's wisdom stayed with {name}, making {topic} shine brighter each day."
                ],
                breathing="Breathe like crystal formation: slow and steady, in for 5, hold like growing gems for 3, out for 7.",
                moral="True learning happens slowly and beautifully, like crystals forming over time.",
                tone_map={
                    "Gentle": "careful as gem cutters",
                    "Adventurous": "brave as cave explorers",
                    "Funny": "sparkling with crystal humor",
                    "Magical": "brilliant as living diamonds",
                    "Soothing": "calm as deep earth"
                },
                title_label="Learning Adventure",
                default_name="the student",
                default_age="8",
                default_topic="wisdom"
            ),
            
            # Additional 27 more templates following the same pattern...
            # [Truncated for space - would include Cloud City, Time Garden, Rainbow Bridge, etc.]
        ]
    
    def _get_french_templates(self) -> List[StoryTemplate]:
        """French story templates with cultural authenticity"""
        return [
            StoryTemplate(
                name="Château des Nuages",
                opening=[
                    "Dans un château flottant, {name}, âgé de {age} ans, découvrait {topic} parmi les nuages dorés.",
                    "Au-dessus des toits de Paris, {name}, {age}, rêvait de {topic} dans des tours de nuages.",
                    "Où le ciel rencontre les rêves, {name}, {age} ans, trouvait {topic} dansant avec les étoiles."
                ],
                segments=[
                    "Le Roi des Nuages invita {name}, {tone}, à comprendre {topic} dans sa salle de bal céleste.",
                    "Des anges français chantèrent à {name} des chansons sur {topic} et l'amour.",
                    "Dans les jardins de nuages, {name} apprit {tone} comment {topic} fleurit dans les cœurs.",
                    "La Reine des Étoiles enseigna à {name} que {topic} unit tous les enfants du monde.",
                    "Un arc-en-ciel magique porta {name} vers des leçons précieuses sur {topic}."
                ],
                closing=[
                    "De retour dans son lit, {name} sentait le château veiller sur ses rêves de {topic}.",
                    "Les nuages français berçaient {name} avec des mélodies douces sur {topic}.",
                    "Dans le sommeil, {name} gardait {topic} comme un trésor français dans son cœur."
                ],
                breathing="Respire comme les nuages français: inspire pendant 4, retiens comme la Tour Eiffel pendant 2, expire pendant 6.",
                moral="L'amour et la gentillesse sont les plus beaux châteaux que nous puissions construire.",
                tone_map={
                    "Doux": "délicatement comme une brise parisienne",
                    "Aventurier": "courageusement comme D'Artagnan",
                    "Drôle": "joyeusement comme un mime",
                    "Magique": "mystérieusement comme Merlin",
                    "Apaisant": "paisiblement comme la Seine"
                },
                title_label="Conte Français",
                default_name="l'enfant",
                default_age="6",
                default_topic="l'amitié"
            )
            # Additional French templates would follow...
        ]
    
    def _get_spanish_templates(self) -> List[StoryTemplate]:
        """Spanish story templates with Hispanic cultural elements"""
        return [
            StoryTemplate(
                name="Jardín de Mariposas Mágicas",
                opening=[
                    "En un jardín donde vuelan mariposas de colores, {name}, de {age} años, descubrió {topic} en cada flor.",
                    "Bajo el sol mexicano, {name}, {age}, soñaba con {topic} mientras danzaba con mariposas.",
                    "En un valle lleno de flores, {name}, de {age} años, encontró {topic} pintado en alas de cristal."
                ],
                segments=[
                    "La Mariposa Dorada enseñó a {name}, {tone}, que {topic} vuela libre en corazones puros.",
                    "Entre rosas y jazmines, {name} aprendió cómo {topic} perfuma el alma.",
                    "Un colibrí sabio susurró a {name} secretos sobre {topic} y la felicidad.",
                    "En el Árbol de los Deseos, {name} descubrió {tone} que {topic} crece con amor.",
                    "Las mariposas arcoíris llevaron a {name} a entender {topic} como un regalo divino."
                ],
                closing=[
                    "En sus sueños, {name} volaba con mariposas, llevando {topic} a otros niños.",
                    "El jardín vivía en el corazón de {name}, donde {topic} florecía eternamente.",
                    "Con alas de sueños, {name} guardaba {topic} como el tesoro más precioso."
                ],
                breathing="Respira como las mariposas: suave entrada por 4, pausa como flor por 2, salida gentil por 6.",
                moral="La belleza verdadera viene de un corazón lleno de amor y bondad.",
                tone_map={
                    "Suave": "tiernamente como brisa tropical",
                    "Aventurero": "valientemente como conquistador",
                    "Divertido": "alegremente como fiesta",
                    "Mágico": "misteriosamente como leyenda azteca",
                    "Tranquilizador": "pacíficamente como playa al atardecer"
                },
                title_label="Cuento Mágico",
                default_name="el niño",
                default_age="6", 
                default_topic="la amistad"
            )
            # Additional Spanish templates would follow...
        ]
    
    def _initialize_therapeutic_elements(self) -> Dict[str, List[str]]:
        """Initialize therapeutic breathing and mindfulness elements"""
        return {
            "breathing_exercises": [
                "Breathe in through the nose for 3, hold for 2, breathe out slowly for 4. Repeat softly three times.",
                "Take a deep breath like smelling a flower for 4, hold like a gentle pause for 2, release like a soft sigh for 6.",
                "Inhale slowly like filling a balloon for 4, pause like floating for 3, exhale like a gentle breeze for 5.",
                "Breathe in peace for 3, hold gratitude for 2, breathe out worries for 5.",
                "Gentle breath in like morning light for 4, golden pause for 2, soft release like evening for 6."
            ],
            "mindfulness_moments": [
                "Notice how your body feels safe and warm in bed, like a cozy nest.",
                "Feel your heart beating steadily, like a gentle drum of peace.",
                "Listen to the quiet sounds around you, each one a friend watching over your sleep.",
                "Imagine your breath as golden light filling your whole body with calm.",
                "Feel yourself sinking softly into your pillow, like floating on a cloud of love."
            ],
            "affirmations": [
                "You are loved, you are safe, you are enough exactly as you are.",
                "Every breath brings you peace, every heartbeat brings you calm.",
                "You carry kindness in your heart that makes the world more beautiful.",
                "Your dreams are safe spaces where wonderful things grow.",
                "Tomorrow holds new adventures, and you are ready for them all."
            ]
        }
    
    def _initialize_character_traits(self) -> Dict[str, List[str]]:
        """Initialize character development elements"""
        return {
            "positive_traits": [
                "brave", "kind", "curious", "creative", "thoughtful", "gentle", 
                "wise", "caring", "patient", "joyful", "peaceful", "loving"
            ],
            "growth_moments": [
                "learning to be patient", "discovering inner strength", "finding courage",
                "sharing with others", "solving problems creatively", "showing compassion",
                "embracing differences", "overcoming fears", "building friendships"
            ]
        }
    
    def _initialize_wisdom_phrases(self) -> Dict[str, List[str]]:
        """Initialize age-appropriate wisdom and life lessons"""
        return {
            "universal_truths": [
                "Kindness is a language every heart understands",
                "The smallest acts of love create the biggest changes",
                "Every challenge teaches us something valuable",
                "We grow stronger by helping others grow too",
                "Peace begins in our own hearts",
                "Every person has something beautiful to share",
                "Mistakes are just practice for getting better",
                "Love multiplies when we share it"
            ],
            "emotional_intelligence": [
                "It's okay to feel all your feelings",
                "Listening to others is a gift we can always give", 
                "Taking deep breaths helps our minds feel clearer",
                "Everyone needs comfort and kindness sometimes",
                "We can choose to respond with love instead of anger",
                "Understanding others makes friendship stronger"
            ]
        }
    
    def generate_story(
        self, 
        language: str = "English",
        child_name: str = None,
        child_age: str = None,
        topic: str = None,
        tone: str = "Soothing",
        template_name: str = None
    ) -> Dict[str, str]:
        """
        Generate a complete therapeutic bedtime story
        
        Args:
            language: Story language
            child_name: Child's name for personalization
            child_age: Child's age
            topic: Main topic/theme for the story
            tone: Emotional tone of the story
            template_name: Specific template to use (optional)
            
        Returns:
            Dictionary containing complete story components
        """
        
        # Validate and set defaults
        if language not in self.story_templates:
            language = "English"
            
        templates = self.story_templates[language]
        
        # Select template
        if template_name:
            template = next((t for t in templates if t.name == template_name), templates[0])
        else:
            template = random.choice(templates)
        
        # Set parameters with intelligent defaults
        name = child_name or template.default_name
        age = child_age or template.default_age
        story_topic = topic or template.default_topic
        
        # Get tone mapping
        tone_phrase = template.tone_map.get(tone, template.tone_map["Soothing"])
        
        # Generate story components
        opening = random.choice(template.opening).format(
            name=name, age=age, topic=story_topic
        )
        
        # Select 3-5 segments for optimal length
        selected_segments = random.sample(template.segments, min(5, len(template.segments)))
        story_body = "\n\n".join([
            segment.format(name=name, topic=story_topic, tone=tone_phrase)
            for segment in selected_segments
        ])
        
        closing = random.choice(template.closing).format(
            name=name, topic=story_topic
        )
        
        # Add therapeutic elements
        breathing_exercise = template.breathing
        mindfulness = random.choice(self.therapeutic_elements["mindfulness_moments"])
        affirmation = random.choice(self.therapeutic_elements["affirmations"])
        
        # Compile complete story
        complete_story = f"{opening}\n\n{story_body}\n\n{closing}"
        
        return {
            "title": f"{template.title_label}: {template.name}",
            "story": complete_story,
            "breathing_exercise": breathing_exercise,
            "mindfulness_moment": mindfulness,
            "affirmation": affirmation,
            "moral": template.moral,
            "metadata": {
                "template": template.name,
                "language": language,
                "tone": tone,
                "child_name": name,
                "child_age": age,
                "topic": story_topic,
                "generated_at": datetime.now().isoformat()
            }
        }
    
    def get_available_templates(self, language: str = "English") -> List[str]:
        """Get list of available story templates for a language"""
        if language not in self.story_templates:
            language = "English"
        return [template.name for template in self.story_templates[language]]
    
    def get_supported_languages(self) -> List[str]:
        """Get list of supported languages"""
        return self.languages
    
    def export_story_json(self, story_data: Dict) -> str:
        """Export story as formatted JSON"""
        return json.dumps(story_data, indent=2, ensure_ascii=False)
    
    def batch_generate(
        self, 
        count: int, 
        language: str = "English",
        **kwargs
    ) -> List[Dict[str, str]]:
        """Generate multiple stories with variations"""
        stories = []
        for _ in range(count):
            story = self.generate_story(language=language, **kwargs)
            stories.append(story)
        return stories

# Usage Example and Integration Functions
def create_bedtime_story_app():
    """Example function showing how to integrate with main app"""
    generator = BedtimeStoryGenerator()
    
    # Example usage
    story = generator.generate_story(
        language="English",
        child_name="Emma", 
        child_age="7",
        topic="friendship",
        tone="Magical"
    )
    
    return story

def cli_interface():
    """Command-line interface for testing"""
    generator = BedtimeStoryGenerator()
    
    print("🌟 Advanced Bedtime Story Generator 🌟")
    print("=" * 50)
    
    # Get user input
    languages = generator.get_supported_languages()
    print(f"Available languages: {', '.join(languages)}")
    language = input("Choose language (default: English): ").strip() or "English"
    
    name = input("Child's name: ").strip()
    age = input("Child's age: ").strip()
    topic = input("Story topic (e.g., friendship, courage): ").strip()
    
    tones = ["Gentle", "Adventurous", "Funny", "Magical", "Soothing"]
    print(f"Available tones: {', '.join(tones)}")
    tone = input("Story tone (default: Soothing): ").strip() or "Soothing"
    
    # Generate story
    story_data = generator.generate_story(
        language=language,
        child_name=name,
        child_age=age, 
        topic=topic,
        tone=tone
    )
    
    # Display results
    print("\n" + "=" * 50)
    print(story_data["title"])
    print("=" * 50)
    print(story_data["story"])
    print("\n💨 BREATHING EXERCISE:")
    print(story_data["breathing_exercise"])
    print("\n🧘 MINDFULNESS MOMENT:")  
    print(story_data["mindfulness_moment"])
    print("\n💝 AFFIRMATION:")
    print(story_data["affirmation"])
    print("\n📚 MORAL:")
    print(story_data["moral"])
    
    return story_data

if __name__ == "__main__":
    # Run CLI interface for testing
    cli_interface()
