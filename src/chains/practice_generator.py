from langchain.chains import LLMChain
from langchain.output_parsers import StrOutputParser
from src.utils.llm_init import initialize_llm
from src.prompts.curriculum import PRACTICE_QUESTION_PROMPT
from src.utils.logger import setup_logger
import json

logger = setup_logger(__name__)

class PracticeGenerator:
    def __init__(self):
        try:
            self.llm = initialize_llm()
            self.chain = PRACTICE_QUESTION_PROMPT | self.llm | StrOutputParser()
            logger.info("PracticeGenerator initialized")
        except Exception as e:
            logger.error(f"Error initializing PracticeGenerator: {str(e)}")
            raise
    
    def generate_question(self, topic: str, difficulty: str = "medium", question_type: str = "mcq"):
        try:
            logger.info(f"Generating {question_type} question for {topic} at {difficulty} level")
            result = self.chain.invoke({
                "topic": topic,
                "difficulty": difficulty,
                "question_type": question_type
            })
            logger.info("Question generated successfully")
            return result
        except Exception as e:
            logger.error(f"Error generating question: {str(e)}")
            raise
    
    def generate_adaptive_questions(self, topic: str, student_performance: float):
        try:
            # Determine difficulty based on student performance
            if student_performance >= 80:
                difficulty = "hard"
            elif student_performance >= 60:
                difficulty = "medium"
            else:
                difficulty = "easy"
            
            logger.info(f"Generating adaptive question with difficulty: {difficulty}")
            return self.generate_question(topic, difficulty)
        except Exception as e:
            logger.error(f"Error generating adaptive question: {str(e)}")
            raise
    
    def generate_question_batch(self, topic: str, count: int = 5, difficulty: str = "medium"):
        try:
            logger.info(f"Generating batch of {count} questions")
            questions = []
            for i in range(count):
                question = self.generate_question(topic, difficulty)
                questions.append(question)
            return questions
        except Exception as e:
            logger.error(f"Error generating question batch: {str(e)}")
            raise

# Initialize global practice generator
try:
    practice_generator = PracticeGenerator()
except Exception as e:
    logger.error(f"Failed to initialize PracticeGenerator: {str(e)}")
    practice_generator = None
