class TextProcessor:
    def count_words(self, text: str) -> int:
        return len(text.split())
    
    def count_characters(self, text: str) -> int:
        return len(text)
    
    def normalize_text(self, text:str)-> str:
        # Remove espaços extras e converte o texto para minúsculas
        return " ".join(text.lower().split())