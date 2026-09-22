def buildPrompt(userQuery: str, context: list[str]):
    contextText = "\n\n".join(context)
    llmPrompt = f"""Use only the following context from the user's notes to answer the question.
                If the context doesnt contain enough information to answer, say so clearly rather than guessing.
                
                Context: {contextText}
                
                Question: {userQuery}
                """
    
    return llmPrompt
    
