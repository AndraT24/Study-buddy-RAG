from study_buddy_rag.utilities.chunking import embedData
from study_buddy_rag.database.crud import getSimilarChunks

def retrieveContext(userQuery: str):
    embeddedQuery = embedData([userQuery], "query")[0]
    dbSearchResults = getSimilarChunks(embeddedQuery)
    context = [row[0] for row in dbSearchResults]
    return context 