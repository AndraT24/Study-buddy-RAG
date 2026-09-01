# an AI study buddy which uses a vector database
""" Within the ingestion stage of RAG, chunks of study notes are sent to an embedding model.
    Vectors are returned which can be stored in a vector database 
    When a query is made the query is embeded the same way as the chunks.
    The vector db is then searched against the query and the returned vector is prompted to the LLM
 """
 
 
 #retrieving uploaded file

from fastapi import FastAPI, UploadFile, HTTPException
from pdfminer.high_level import extract_text


app = FastAPI()


ACCEPTABLE_FILE_TYPES = "application/pdf"
ACCEPTABLE_FILE_SIZE = 10 * 1024 * 1024 #10MB

@app.post("/uploadfile/")
async def uploadNotes(file: UploadFile | None = None):

    if not file:
        raise HTTPException(status_code=400, detail = "No file uploaded")
    
    elif file.content_type != ACCEPTABLE_FILE_TYPES:
        raise HTTPException(status_code=400, detail = "Unsupported file type")
    
    else:
        spooledFile = file.file 
    
    spooledFile.seek(0)
    fileSize = len(spooledFile.read())
    
    
    if fileSize > ACCEPTABLE_FILE_SIZE:
        raise HTTPException(status_code=440, detail = "File size too large")

    spooledFile.seek(0)
    pdfParsedText = extract_text(spooledFile) #string of text from pfd
    
    print(pdfParsedText)
    print(fileSize)
    return pdfParsedText
    

