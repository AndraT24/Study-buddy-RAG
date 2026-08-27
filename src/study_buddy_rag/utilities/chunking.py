"""
    The following functions deal with processing a file and placing it into a vector database
"""

#String is split into chunks which are placed in a list
#Semantic chunking required for logically splitting string
#Split at paragraphs/headings
#Use NLTK for sentence tokenization

from nltk.tokenize import sent_tokenize
from study_buddy_rag.llm_calls import clientGemini
from google.genai import types

COSINE_SIMILARITY_THRESHOLD = 0.78

def splitIntoSentences(fileContent: str) -> list[str]:
    sentences = sent_tokenize(fileContent)
    return sentences

def embedData(data: list[str]) -> list[list[float]]:
    embeddedData = clientGemini.models.embed_content(
        model = "gemini-embedding-001",
        contents = data,
        config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY")
)
    return [embedding.values for embedding in embeddedData.embeddings]


testText = "Photosynthesis is the process by which plants convert light energy into chemical energy stored in glucose. Chlorophyll molecules in the chloroplasts absorb sunlight, primarily in the red and blue wavelengths, while reflecting green light. Water molecules are split during the light-dependent reactions, releasing oxygen as a byproduct. The resulting ATP and NADPH are then used in the Calvin cycle to fix carbon dioxide into organic molecules. The Great Depression began in 1929 following the stock market crash and lasted for roughly a decade in most industrialized nations. Unemployment in the United States peaked at around 25 percent, and thousands of banks failed as depositors rushed to withdraw their savings. President Franklin Roosevelt introduced the New Deal, a series of programs aimed at economic recovery, job creation, and financial reform. Many of these programs, including Social Security, remain part of the American social safety net today. A bubble sort algorithm repeatedly steps through a list, compares adjacent elements, and swaps them if they are in the wrong order. This process continues until no swaps are needed, indicating the list is fully sorted. While simple to implement, bubble sort has a worst-case time complexity of O(n squared), making it inefficient for large datasets. More efficient algorithms like quicksort or mergesort are generally preferred in practice for anything beyond small or nearly-sorted lists."
testText1 = "Dr. Alvarez began the lecture by reviewing the previous week's material on cellular respiration. She explained that glycolysis occurs in the cytoplasm and produces a net gain of 2 ATP molecules per glucose molecule, roughly 98.6% of which is later used in downstream reactions. ""Does everyone remember the three stages?"" she asked, pausing to check the room. After a brief silence, she continued, walking through the citric acid cycle in detail. This process, she noted, takes place in the mitochondrial matrix and is sometimes referred to as the Krebs cycle, e.g. in older textbooks or Fig. 3.2 of the assigned reading. Toward the end of class, she mentioned that next week's exam would cover chapters 4 through 7... students groaned audibly at this news."

import numpy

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
            currentChunkString += f" {sentences[0]}"  
            currentChunkVectors.append(vector)
            continue
        
        chunkVectorMean = getVectorMean(currentChunkVectors)
        checkThreshold = cosineSimilarity(chunkVectorMean, vector)
            
        if checkThreshold < COSINE_SIMILARITY_THRESHOLD:
            chunks.append(currentChunkString)
            currentChunkVectors = [vector] 
            currentChunkString = sentences[index]

        else:
            currentChunkString += f" {sentences[index]}"  
            currentChunkVectors.append(vector)  
        
    
    if currentChunkString:
        chunks.append(currentChunkString)
            
    return chunks

result = semanticChunkSplit(splitIntoSentences(testText), embedData(splitIntoSentences(testText)))
print(result)



#def uploadToDatabase(fileContent) -> None:
    