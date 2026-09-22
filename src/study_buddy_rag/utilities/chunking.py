"""
    Chunking utilities for RAG ingestion pipeline
    Splits documents into sentences, embeds them and groups them into semantic
    chunks using cosine similarity against a running chunk vector average.
"""

import numpy
from nltk.tokenize import sent_tokenize
from google.genai import types
from study_buddy_rag.llm_calls import clientGemini


COSINE_SIMILARITY_THRESHOLD = 0.78


def splitIntoSentences(fileContent: str) -> list[str]:
    sentences = sent_tokenize(fileContent)
    return sentences

def embedData(data: list[str], taskType: str = "semantic") -> list[list[float]]:
    if taskType == "semantic":
        configuration = types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY", output_dimensionality=768)
    
    elif taskType == "document":
        configuration = types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT", output_dimensionality=768)
    
    elif taskType == "query":
        configuration = types.EmbedContentConfig(task_type="RETRIEVAL_QUERY", output_dimensionality=768)     
    
    else:
        raise ValueError(f"Invalid task type: {taskType}")
        
    embeddedData = clientGemini.models.embed_content(
        model = "gemini-embedding-001",
        contents = data,
        config = configuration
    )
    return [embedding.values for embedding in embeddedData.embeddings]


def cosineSimilarity(vectorA: list[float], vectorB: list[float]) -> float:
    """
        Dot product between the two vectors / mag A * mag B    
    """
    a = numpy.array(vectorA).reshape(-1)
    b = numpy.array(vectorB).reshape(-1)
    dotProduct = numpy.dot(a, b)
    
    magVectorA = numpy.linalg.norm(a)
    magVectorB = numpy.linalg.norm(b)
    
    if magVectorA == 0 or magVectorB == 0:
        return 0.0
    
    similarity = round((dotProduct / (magVectorA * magVectorB)), 5)
    
    return similarity



def getVectorMean(chunk: list[list[float]]) -> numpy.ndarray:
    return numpy.mean(numpy.array(chunk), 0)
    #axis = 0 averages down each embedding dimension across all vectors in the chunk
    #preserves vector shape


def semanticChunkSplit(sentences: list[str], embeddedData: list[list[float]]) -> list[str]: 
    """
        Splits ALREADY EMBEDDED DATA
        Use cosine similarity on next sentence and current chunks average
        Once threshold is reached cut off chunk and start a new one
        Groups based on similarity threshold 
    """
    chunks = []
    currentChunkVectors = [] 
    currentChunkString = ""
    

    for index, vector in enumerate(embeddedData):
        if index == 0:
            currentChunkString += f"{sentences[0]}"  
            currentChunkVectors.append(vector)
            continue
        
        chunkVectorMean = getVectorMean(currentChunkVectors)
        checkThreshold = cosineSimilarity(chunkVectorMean, vector)
            
        if checkThreshold < COSINE_SIMILARITY_THRESHOLD:
            chunks.append(currentChunkString)
            currentChunkVectors = [vector] 
            currentChunkString = sentences[index]

        else:
            currentChunkString += f"{sentences[index]}"  
            currentChunkVectors.append(vector)  
        
    
    if currentChunkString:
        chunks.append(currentChunkString)
            
    return chunks
 