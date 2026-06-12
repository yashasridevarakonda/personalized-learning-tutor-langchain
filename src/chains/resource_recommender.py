from langchain.chains import RetrievalQA
from langchain.output_parsers import StrOutputParser
from src.utils.llm_init import initialize_llm
from src.vector_store.qdrant_init import qdrant_store
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class ResourceRecommender:
    def __init__(self):
        try:
            self.llm = initialize_llm()
            if qdrant_store:
                self.vector_store = qdrant_store.get_vector_store()
                self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 5})
                self.qa_chain = RetrievalQA.from_chain_type(
                    llm=self.llm,
                    chain_type="stuff",
                    retriever=self.retriever,
                    return_source_documents=True
                )
            logger.info("ResourceRecommender initialized")
        except Exception as e:
            logger.error(f"Error initializing ResourceRecommender: {str(e)}")
            raise
    
    def recommend_resources(self, topic: str, skill_level: str):
        try:
            query = f"Recommend learning resources for {topic} at {skill_level} level"
            logger.info(f"Recommending resources for: {topic}")
            
            if hasattr(self, 'qa_chain'):
                result = self.qa_chain({"query": query})
                return result
            else:
                logger.warning("Vector store not available, using LLM only")
                return self.llm.invoke(query)
        except Exception as e:
            logger.error(f"Error recommending resources: {str(e)}")
            raise
    
    def add_learning_resources(self, resources: list[str], metadata: list[dict] = None):
        try:
            if qdrant_store:
                qdrant_store.add_documents(resources, metadata)
                logger.info(f"Added {len(resources)} learning resources")
            else:
                logger.warning("Vector store not available")
        except Exception as e:
            logger.error(f"Error adding learning resources: {str(e)}")
            raise

# Initialize global resource recommender
try:
    resource_recommender = ResourceRecommender()
except Exception as e:
    logger.error(f"Failed to initialize ResourceRecommender: {str(e)}")
    resource_recommender = None
