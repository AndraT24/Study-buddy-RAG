import psycopg2 as p
from connection import connection # type: ignore

curs = connection.cursor()

#CREATE

def addNewDocuments(fileName: str) -> int:
    
    try:
        curs.execute("""
                INSERT INTO documents (filename)
                VALUES (%s)
                RETURNING id;
                """,(fileName,))
    
        docID = curs.fetchone()[0]
        connection.commit() 
        return docID #returns new doc id
    
    except p.Error as e:
        connection.rollback()
        raise 
    
    
def addNewChunks(documentID: int, chunks: list[str], embeddings: list[list[float]]):
    try:
        for index, value in enumerate(chunks):
            addNewChunk(documentID, index, value, embeddings[index])
        
        connection.commit()
        
    except p.Error as e:
        connection.rollback()
        raise
  
  
def addNewChunk(documentID: int, chunkIndex: int, text: str, embedding: list[float]):
    curs.execute("""
                INSERT INTO chunks (document_ID, chunk_index, text, embedding)
                VALUES (%s, %s, %s, %s);
                """, (documentID, chunkIndex, text, embedding))

#READ

def getDocument():
    return


def getChunk():
    return



#UPDATE

def updateDocument():
    return


def updateChunk():
    return

#DELETE

def deleteDocument():
    return


def deleteChunk():
    return