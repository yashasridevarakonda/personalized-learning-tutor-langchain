from langchain.chains import ConversationChain
from langchain.output_parsers import StrOutputParser
from src.utils.llm_init import initialize_llm
from src.memory.conversation_memory import get_or_create_memory
from src.prompts.curriculum import CHAT_TUTOR_PROMPT
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class PersonalizedTutorChat:
    def __init__(self, student_id: str):
        try:
            self.student_id = student_id
            self.llm = initialize_llm()
            self.memory = get_or_create_memory(student_id)
            
            self.chain = ConversationChain(
                llm=self.llm,
                memory=self.memory.memory,
                prompt=CHAT_TUTOR_PROMPT,
                verbose=True
            )
            logger.info(f"PersonalizedTutorChat initialized for student {student_id}")
        except Exception as e:
            logger.error(f"Error initializing PersonalizedTutorChat: {str(e)}")
            raise
    
    def chat(self, user_message: str):
        try:
            logger.info(f"Processing message from student {self.student_id}")
            
            # Add user message to memory
            self.memory.add_message("user", user_message)
            
            # Get response from chain
            response = self.chain.predict(input=user_message)
            
            # Add assistant response to memory
            self.memory.add_message("assistant", response)
            
            logger.info("Response generated successfully")
            return response
        except Exception as e:
            logger.error(f"Error in chat: {str(e)}")
            raise
    
    def get_conversation_history(self):
        try:
            return self.memory.get_history()
        except Exception as e:
            logger.error(f"Error retrieving conversation history: {str(e)}")
            raise
    
    def clear_conversation(self):
        try:
            self.memory.clear_history()
            logger.info(f"Cleared conversation for student {self.student_id}")
        except Exception as e:
            logger.error(f"Error clearing conversation: {str(e)}")
            raise

# Global tutor chat instances
tutor_chats = {}

def get_or_create_tutor_chat(student_id: str):
    try:
        if student_id not in tutor_chats:
            tutor_chats[student_id] = PersonalizedTutorChat(student_id)
        return tutor_chats[student_id]
    except Exception as e:
        logger.error(f"Error getting or creating tutor chat for student {student_id}: {str(e)}")
        raise
