from langchain.chains import LLMChain
from langchain.output_parsers import StrOutputParser
from src.utils.llm_init import initialize_llm
from src.prompts.curriculum import CURRICULUM_PROMPT
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class CurriculumGenerator:
    def __init__(self):
        try:
            self.llm = initialize_llm()
            self.chain = CURRICULUM_PROMPT | self.llm | StrOutputParser()
            logger.info("CurriculumGenerator initialized")
        except Exception as e:
            logger.error(f"Error initializing CurriculumGenerator: {str(e)}")
            raise
    
    def generate_curriculum(self, topic: str, skill_level: str, learning_goal: str, timeline: str):
        try:
            logger.info(f"Generating curriculum for topic: {topic}")
            result = self.chain.invoke({
                "topic": topic,
                "skill_level": skill_level,
                "learning_goal": learning_goal,
                "timeline": timeline
            })
            logger.info("Curriculum generated successfully")
            return result
        except Exception as e:
            logger.error(f"Error generating curriculum: {str(e)}")
            raise

# Initialize global curriculum generator
try:
    curriculum_generator = CurriculumGenerator()
except Exception as e:
    logger.error(f"Failed to initialize CurriculumGenerator: {str(e)}")
    curriculum_generator = None
