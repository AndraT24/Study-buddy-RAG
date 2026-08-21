# an AI study buddy which uses a vector database
""" Within the ingestion stage of RAG, chunks of study notes are sent to an embedding model.
    Vectors are returned which can be stored in a vector database 
    When a query is made the query is embeded the same way as the chunks.
    The vector db is then searched against the query and the returned vector is prompted to the LLM
 """
from dotenv import load_dotenv
load_dotenv()
 
import os
from groq import Groq 

"""
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
chatCompletion = client.chat.completions.create(
    
    messages = [
        {
            "role":"user",
            "content": "", #here will be entered what the user is asking with data from vector db
        }
    ],
    model = "llama-3.1-8b-instant",
)

print(chatCompletion.choices[0].message.content)

"""


#retrieving study notes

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
    


"""
    The following functions deal with processing file and placing it into a vector database
"""


#String is split into chunks which are placed in a list
#Semantic chunking required for logically splitting string
#Split at paragraphs/headings
#Use NLTK for sentence tokenization

import nltk
from nltk.tokenize import sent_tokenize

def splitIntoSentences(fileContent: str) -> list[str]:
    sentences = sent_tokenize(fileContent)
    print(sentences)
    return sentences


def embedData(data: list[str]) -> list[float]:
    return


def splitIntoChunks(fileContent: str) -> list[str]:
    """
        First split into sentences which are embedded into vectors
        Use cosine similarity for each pair of sentences to group them
        Groups based on similarity threshold and max token size
    """
    
    
    return 


def embedChunks(chunks: list[str]) -> list[list[float]]:
    return


def uploadToDatabase(fileContent) -> None:
    splitIntoChunks(fileContent)
    embedChunks()

