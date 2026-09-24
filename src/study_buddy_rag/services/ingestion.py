from study_buddy_rag.utilities.chunking import *
from study_buddy_rag.database.crud import addNewChunks, addNewDocuments

"""
    Single master function
    Takes fileContent + fileName and returns document ID
"""


def processFile(fileContent: str, fileName: str) -> list[str]:
    #PROCESS
    sentences = splitIntoSentences(fileContent)
    embeddedData = embedData(sentences)
    chunks = semanticChunkSplit(sentences, embeddedData)
    
    return chunks


def storeFile(chunks: list[str], fileName: str) -> int:
    documentID = addNewDocuments(fileName)
    embeddedChunks = embedData(chunks, "document")
    addNewChunks(documentID, chunks, embeddedChunks)
    
    return documentID