def buildPromptQuery(userQuery: str, context: list[str]) -> str:
    contextText = "\n\n".join(context)
    llmPrompt = f"""Use only the following context from the user's notes to answer the question.
                If the context doesnt contain enough information to answer, say so clearly rather than guessing.
                
                Context: {contextText}
                
                Question: {userQuery}
                """
    
    return llmPrompt

def buildPromptFlashcards(context: list[str]) -> str:
    contextText = "\n\n".join(context)
    llmPrompt = f"""
            You are an AI study assistant that creates high-quality flashcards from study notes.

            Using ONLY the provided context, generate flashcards that test important concepts, definitions, processes, and relationships.

            Rules:
            - Do not introduce information that is not present in the context.
            - Focus on understanding rather than trivial details.
            - Each flashcard should test one concept.
            - Questions should be clear and specific.
            - Answers should be concise but complete.
            - Avoid duplicate flashcards.
            - Create 3-5 flashcards depending on how much useful information is available.

            Return the flashcards as valid JSON in exactly this format:

            {{
            "flashcards": [
                "question": "",
                "answer": ""
            ]
            }}

            Context:
            {contextText}

                """
    return llmPrompt
