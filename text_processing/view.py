from text_processing.controller import TextProcessingController

def show_text_analysis(text: str) -> None:
    controller = TextProcessingController()
    result = controller.analyze_text(text)
    
    print("Análise de Texto")
    print("----------------")
    print(f"Texto original: {result['original_text']}")
    print(f"Texto normalizado: {result['normalized_text']}")
    print(f"Quantidade de palavras: {result['word_count']}")
    print(f"Quantidade de caracteres: {result['character_count']}")