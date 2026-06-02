from text_processing.model import TextProcessor

class TextProcessingController:
    def __init__(self):
        self.text_processor = TextProcessor()
        
    def analyze_text(self, text: str) -> dict:
        # Organiza os resultados do processamento em um dicionário
        return {
            "original_text": text,
            "normalized_text": self.text_processor.normalize_text(text),
            "word_count": self.text_processor.count_words(text),
            "character_count": self.text_processor.count_characters(text)
        }