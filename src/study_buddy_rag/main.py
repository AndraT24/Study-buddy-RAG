# an AI study buddy which uses a vector database
""" Within the ingestion stage of RAG, chunks of study notes are sent to an embedding model.
    Vectors are returned which can be stored in a vector database 
    When a query is made the query is embeded the same way as the chunks.
    The vector db is then searched against the query and the returned vector is prompted to the LLM
 """

import pymupdf4llm
import pymupdf
from fastapi import FastAPI, UploadFile, HTTPException

app = FastAPI()


ACCEPTABLE_FILE_TYPES = "application/pdf"
ACCEPTABLE_FILE_SIZE = 10 * 1024 * 1024 #10MB

from study_buddy_rag.services.ingestion import *
from study_buddy_rag.services.retrieval import retrieveContext
from study_buddy_rag.services.promptBuilder import buildPromptQuery
from study_buddy_rag.llm_calls import promptGroq
from study_buddy_rag.services.flashcardGeneration import generateFlashcards

@app.post("/uploadfile/")
async def uploadNotes(file: UploadFile | None = None):

    if not file:
        raise HTTPException(status_code=400, detail = "No file uploaded")
    
    elif file.content_type != ACCEPTABLE_FILE_TYPES:
        raise HTTPException(status_code=400, detail = "Unsupported file type")
    
    fileBytes = await file.read()
    
    if len(fileBytes) > ACCEPTABLE_FILE_SIZE:
        raise HTTPException(status_code=413, detail = "File size too large")

    try:
        document = pymupdf.Document(stream = fileBytes, filetype = "pdf")
        text = pymupdf4llm.to_markdown(document)
    
    except Exception as e:
        print(f"Error parsing file: {e}")
        raise HTTPException(status_code=500, detail="Failed to parse PDF")