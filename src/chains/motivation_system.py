from langchain.chains import LLMChain
from langchain.output_parsers import StrOutputParser
from src.utils.llm_init import initialize_llm
from src.prompts.curriculum import MOTIVATION_PROMPT
from src.utils.logger import setup_logger
from datetime import datetime, timedelta
import json
import os

logger = setup_logger(__name__)

class MotivationSystem:
    def __init__(self):
        try:
            self.llm = initialize_llm()
            self.chain = MOTIVATION_PROMPT | self.llm | StrOutputParser()
            self.streak_file = "data/streaks.json"
            os.makedirs("data", exist_ok=True)
            logger.info("MotivationSystem initialized")
        except Exception as e:
            logger.error(f"Error initializing MotivationSystem: {str(e)}")
            raise
    
    def generate_motivation(self, student_name: str, progress: float, streak: int):
        try:
            logger.info(f"Generating motivation for {student_name}")
            result = self.chain.invoke({
                "student_name": student_name,
                "progress": progress,
                "streak": streak
            })
            return result
        except Exception as e:
            logger.error(f"Error generating motivation: {str(e)}")
            raise
    
    def update_streak(self, student_id: str):
        try:
            streaks = self._load_streaks()
            today = datetime.now().date().isoformat()
            
            if student_id not in streaks:
                streaks[student_id] = {
                    "current_streak": 1,
                    "last_date": today,
                    "max_streak": 1
                }
            else:
                last_date = datetime.fromisoformat(streaks[student_id]["last_date"]).date()
                today_date = datetime.now().date()
                
                if (today_date - last_date).days == 1:
                    # Consecutive day
                    streaks[student_id]["current_streak"] += 1
                    streaks[student_id]["max_streak"] = max(
                        streaks[student_id]["max_streak"],
                        streaks[student_id]["current_streak"]
                    )
                elif (today_date - last_date).days > 1:
                    # Streak broken
                    streaks[student_id]["current_streak"] = 1
                
                streaks[student_id]["last_date"] = today
            
            self._save_streaks(streaks)
            logger.info(f"Updated streak for student {student_id}")
            return streaks[student_id]["current_streak"]
        except Exception as e:
            logger.error(f"Error updating streak: {str(e)}")
            raise
    
    def get_streak(self, student_id: str) -> int:
        try:
            streaks = self._load_streaks()
            return streaks.get(student_id, {}).get("current_streak", 0)
        except Exception as e:
            logger.error(f"Error getting streak: {str(e)}")
            raise
    
    def award_badge(self, student_id: str, badge_name: str):
        try:
            badges_file = "data/badges.json"
            badges = {}
            
            if os.path.exists(badges_file):
                with open(badges_file, 'r') as f:
                    badges = json.load(f)
            
            if student_id not in badges:
                badges[student_id] = []
            
            if badge_name not in badges[student_id]:
                badges[student_id].append(badge_name)
                
                with open(badges_file, 'w') as f:
                    json.dump(badges, f, indent=2)
                
                logger.info(f"Awarded badge '{badge_name}' to student {student_id}")
            
            return badge_name
        except Exception as e:
            logger.error(f"Error awarding badge: {str(e)}")
            raise
    
    def get_badges(self, student_id: str) -> list:
        try:
            badges_file = "data/badges.json"
            
            if os.path.exists(badges_file):
                with open(badges_file, 'r') as f:
                    badges = json.load(f)
                return badges.get(student_id, [])
            
            return []
        except Exception as e:
            logger.error(f"Error getting badges: {str(e)}")
            raise
    
    def _load_streaks(self) -> dict:
        try:
            if os.path.exists(self.streak_file):
                with open(self.streak_file, 'r') as f:
                    return json.load(f)
            return {}
        except Exception as e:
            logger.error(f"Error loading streaks: {str(e)}")
            return {}
    
    def _save_streaks(self, streaks: dict):
        try:
            with open(self.streak_file, 'w') as f:
                json.dump(streaks, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving streaks: {str(e)}")
            raise

# Initialize global motivation system
try:
    motivation_system = MotivationSystem()
except Exception as e:
    logger.error(f"Failed to initialize MotivationSystem: {str(e)}")
    motivation_system = None
