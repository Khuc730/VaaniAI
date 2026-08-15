from src.language_detector import detect_language


test_inputs = [
    "What is machine learning?",
    "मशीन लर्निंग क्या है?",
    "Machine learning kya hota hai?",
    "Mujhe Python samjhao",
    "Can you explain Python?",
]


for text in test_inputs:

    language = detect_language(text)

    print(f"{text}")
    print(f"Language: {language}")
    print("-" * 40)