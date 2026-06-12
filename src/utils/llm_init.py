from langchain_community.llms import Ollama
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

def initialize_llm():
    try:
        if settings.llm_provider.lower() == "ollama":
            logger.info(f"Initializing Ollama LLM with model: {settings.ollama_model}")
            return Ollama(
                base_url=settings.ollama_base_url,
                model=settings.ollama_model,
                temperature=settings.temperature,
                top_p=settings.top_p,
            )
        
        elif settings.llm_provider.lower() == "openai":
            logger.info("Initializing OpenAI LLM")
            return ChatOpenAI(
                api_key=settings.openai_api_key,
                temperature=settings.temperature,
                max_tokens=settings.max_tokens,
            )
        
        elif settings.llm_provider.lower() == "gemini":
            logger.info("Initializing Google Generative AI (Gemini)")
            return ChatGoogleGenerativeAI(
                google_api_key=settings.google_api_key,
                model="gemini-pro",
                temperature=settings.temperature,
            )
        
        else:
            raise ValueError(f"Unknown LLM provider: {settings.llm_provider}")
    
    except Exception as e:
        logger.error(f"Error initializing LLM: {str(e)}")
        raise

def initialize_embeddings():
    try:
        from langchain_community.embeddings import OllamaEmbeddings
        logger.info(f"Initializing embeddings with model: {settings.embeddings_model}")
        return OllamaEmbeddings(
            base_url=settings.ollama_base_url,
            model=settings.embeddings_model,
        )
    except Exception as e:
        logger.error(f"Error initializing embeddings: {str(e)}")
        raise
