import psycopg2
from connection import connection # type: ignore

curs = connection.cursor()

#CREATE

def addNewDocuments(fileName: str) -> int:
    curs.execute("""
                INSERT INTO documents (filename)
                VALUES (%s)
                RETURNING id;
                """,(fileName,))
    
    docID = curs.fetchone()[0]
    connection.commit() 
    return docID #returns new doc id

print(addNewDocuments("test.pdf"))

def addNewChunk(documentID: int, chunkIndex: int, text: str, embedding: list[float]):
    
    return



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