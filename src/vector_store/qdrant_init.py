from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from langchain_community.vectorstores import Qdrant
from src.config import settings
from src.utils.logger import setup_logger
from src.utils.llm_init import initialize_embeddings

logger = setup_logger(__name__)

class QdrantVectorStore:
    def __init__(self):
        try:
            self.client = QdrantClient(
                url=settings.qdrant_url,
                api_key=settings.qdrant_api_key if settings.qdrant_api_key else None
            )
            self.embeddings = initialize_embeddings()
            self.collection_name = settings.qdrant_collection_name
            logger.info(f"Connected to Qdrant at {settings.qdrant_url}")
        except Exception as e:
            logger.error(f"Error initializing Qdrant: {str(e)}")
            raise
    
    def create_collection(self, vector_size: int = 384):
        try:
            collections = self.client.get_collections()
            collection_names = [col.name for col in collections.collections]
            
            if self.collection_name not in collection_names:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
                )
                logger.info(f"Created collection: {self.collection_name}")
            else:
                logger.info(f"Collection {self.collection_name} already exists")
        except Exception as e:
            logger.error(f"Error creating collection: {str(e)}")
            raise
    
    def add_documents(self, documents: list[str], metadata: list[dict] = None):
        try:
            vector_store = Qdrant.from_texts(
                texts=documents,
                embedding=self.embeddings,
                client=self.client,
                collection_name=self.collection_name,
                metadatas=metadata
            )
            logger.info(f"Added {len(documents)} documents to Qdrant")
            return vector_store
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def search(self, query: str, k: int = 5):
        try:
            vector_store = Qdrant(
                client=self.client,
                collection_name=self.collection_name,
                embedding_function=self.embeddings.embed_query
            )
            results = vector_store.similarity_search(query, k=k)
            logger.info(f"Search completed for query: {query}")
            return results
        except Exception as e:
            logger.error(f"Error searching: {str(e)}")
            raise
    
    def get_vector_store(self):
        try:
            return Qdrant(
                client=self.client,
                collection_name=self.collection_name,
                embedding_function=self.embeddings.embed_query
            )
        except Exception as e:
            logger.error(f"Error getting vector store: {str(e)}")
            raise

# Initialize global vector store
try:
    qdrant_store = QdrantVectorStore()
    qdrant_store.create_collection()
except Exception as e:
    logger.error(f"Failed to initialize Qdrant: {str(e)}")
    qdrant_store = None
