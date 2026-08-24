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


#testText = "Dr. Alvarez began the lecture by reviewing the previous week's material on cellular respiration. She explained that glycolysis occurs in the cytoplasm and produces a net gain of 2 ATP molecules per glucose molecule, roughly 98.6% of which is later used in downstream reactions. ""Does everyone remember the three stages?"" she asked, pausing to check the room. After a brief silence, she continued, walking through the citric acid cycle in detail. This process, she noted, takes place in the mitochondrial matrix and is sometimes referred to as the Krebs cycle, e.g. in older textbooks or Fig. 3.2 of the assigned reading. Toward the end of class, she mentioned that next week's exam would cover chapters 4 through 7... students groaned audibly at this news."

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
    
    similarity = round((dotProduct / (magVectorA * magVectorB)), 5)
    
    return similarity


def splitIntoChunks(fileContent: str) -> list[str]:
    """
        First split into sentences which are embedded into vectors use embedData(splitIntoSentences())
        Use cosine similarity for each pair of sentences to group them - pandas
        Groups based on similarity threshold and max token size
    """
    
    
    return 


def embedChunks(chunks: list[str]) -> list[list[float]]:
    return


def uploadToDatabase(fileContent) -> None:
    splitIntoChunks(fileContent)
    embedChunks()