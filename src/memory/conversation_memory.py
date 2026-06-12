from langchain.memory import ConversationBufferMemory, ConversationSummaryMemory
from src.utils.llm_init import initialize_llm
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class ConversationMemoryManager:
    def __init__(self, student_id: str, memory_type: str = "buffer"):
        try:
            self.student_id = student_id
            self.memory_type = memory_type
            self.llm = initialize_llm()
            
            if memory_type == "buffer":
                self.memory = ConversationBufferMemory(
                    memory_key="chat_history",
                    return_messages=True
                )
            elif memory_type == "summary":
                self.memory = ConversationSummaryMemory(
                    llm=self.llm,
                    memory_key="chat_history",
                    return_messages=True
                )
            else:
                raise ValueError(f"Unknown memory type: {memory_type}")
            
            logger.info(f"Conversation memory initialized for student {student_id}")
        except Exception as e:
            logger.error(f"Error initializing conversation memory: {str(e)}")
            raise
    
    def add_message(self, role: str, content: str):
        try:
            if role == "user":
                self.memory.chat_memory.add_user_message(content)
            elif role == "assistant":
                self.memory.chat_memory.add_ai_message(content)
            logger.debug(f"Added {role} message to memory")
        except Exception as e:
            logger.error(f"Error adding message to memory: {str(e)}")
            raise
    
    def get_history(self):
        try:
            return self.memory.chat_memory.messages
        except Exception as e:
            logger.error(f"Error retrieving chat history: {str(e)}")
            raise
    
    def clear_history(self):
        try:
            self.memory.chat_memory.clear()
            logger.info(f"Cleared conversation history for student {self.student_id}")
        except Exception as e:
            logger.error(f"Error clearing chat history: {str(e)}")
            raise
    
    def get_memory_variables(self):
        try:
            return self.memory.load_memory_variables({})
        except Exception as e:
            logger.error(f"Error loading memory variables: {str(e)}")
            raise

# Memory storage for multiple students
student_memories = {}

def get_or_create_memory(student_id: str, memory_type: str = "buffer"):
    try:
        if student_id not in student_memories:
            student_memories[student_id] = ConversationMemoryManager(student_id, memory_type)
        return student_memories[student_id]
    except Exception as e:
        logger.error(f"Error getting or creating memory for student {student_id}: {str(e)}")
        raise
