import json

from study_buddy_rag.services.promptBuilder import buildPromptFlashcards
from study_buddy_rag.llm_calls import promptGroq


def generateFlashcards(fileChunks: list[str]) -> list[dict[str, str]]:
    flashcards = []
    for i in range(0, len(fileChunks), 5):
        prompt = buildPromptFlashcards(fileChunks[i: i + 5])
        response = promptGroq(prompt)
        
        try:
            flashcardsJSON = json.loads(response)
            flashcards.extend(flashcardsJSON["flashcards"])
        
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Invalid JSON syntax: {e}\nEffected chunks: {fileChunks[i: i + 5]}")
            continue
            
    return flashcards