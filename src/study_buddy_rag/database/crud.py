import psycopg2 as p
from psycopg2.extensions import cursor
from study_buddy_rag.database.connection import connection # type: ignore

#upgrade to connection pool 

#CREATE

def addNewDocuments(fileName: str) -> int:
    curs = connection.cursor()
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
    
    finally:
        curs.close()
    
    
def addNewChunks(documentID: int, chunks: list[str], embeddings: list[list[float]]):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have same length")
    
    curs = connection.cursor()
    try:
        for index, value in enumerate(chunks):
            addNewChunk(documentID, index, value, embeddings[index], curs)
        connection.commit()
        
    except p.Error as e:
        connection.rollback()
        raise
    
    finally:
            curs.close()
  
  
def addNewChunk(documentID: int, chunkIndex: int, text: str, embedding: list[float], curs: cursor):
    curs.execute("""
            INSERT INTO chunks (document_ID, chunk_index, text, embedding)
            VALUES (%s, %s, %s, %s);
            """, (documentID, chunkIndex, text, embedding))


def addNewFlashcard(documentID: int, flashcards: list[dict[str, str]]):
    curs = connection.cursor()
    
    try:
        for flashcard in flashcards:
            curs.execute("""
                         INSERT INTO flashcards (document_id, question, answer)
                         VALUES (%s, %s, %s);
                         """, 
                         (documentID, flashcard["question"], flashcard["answer"]))
        
        connection.commit()
        
    except p.Error as e:
        connection.rollback()
        raise
        
    finally:
        curs.close()
        
    
    
#READ

def getSimilarChunks(queryEmbedding: list[float]) -> list:
    curs = connection.cursor()
    try:
        curs.execute("""
                    SELECT text, embedding <=> %s::vector AS distance
                    FROM chunks
                    ORDER BY embedding <=> %s::vector
                    LIMIT 5;
                    """, (queryEmbedding, queryEmbedding))
        
        results = curs.fetchall()
        return results
   
    except p.Error as e:
        connection.rollback()
        raise
    
    finally:
            curs.close()


#DELETE

def deleteDocument(id: int, fileName: str):
    curs = connection.cursor()
    try:
        curs.execute("""
                    DELETE FROM documents
                    WHERE id = %s AND filename = %s;
                    """, (id, fileName))
        
        connection.commit()
    
    except p.Error as e:
        connection.rollback()
        raise
    
    finally:
            curs.close()
        


def deleteChunk(chunkId: int, chunkIndex: int):
    curs = connection.cursor()
    try:
        curs.execute("""
                 DELETE FROM chunks
                 WHERE id = %s AND chunk_index = %s;
                 """, (chunkId, chunkIndex))
        
        connection.commit()
    
    except p.Error as e:
        connection.rollback()
        raise
    
    finally:
            curs.close()
        
        

    
