import json
import os
from datetime import datetime
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class ProgressTracker:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
    
    def _get_progress_file(self, student_id: str) -> str:
        return os.path.join(self.data_dir, f"{student_id}_progress.json")
    
    def save_progress(self, student_id: str, progress_data: dict):
        try:
            file_path = self._get_progress_file(student_id)
            progress_data['last_updated'] = datetime.now().isoformat()
            
            with open(file_path, 'w') as f:
                json.dump(progress_data, f, indent=2)
            
            logger.info(f"Progress saved for student {student_id}")
        except Exception as e:
            logger.error(f"Error saving progress: {str(e)}")
            raise
    
    def load_progress(self, student_id: str) -> dict:
        try:
            file_path = self._get_progress_file(student_id)
            
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    return json.load(f)
            else:
                logger.warning(f"No progress file found for student {student_id}")
                return {}
        except Exception as e:
            logger.error(f"Error loading progress: {str(e)}")
            raise
    
    def update_completion(self, student_id: str, topic: str, completion_percentage: float):
        try:
            progress = self.load_progress(student_id)
            
            if 'topics' not in progress:
                progress['topics'] = {}
            
            progress['topics'][topic] = {
                'completion': completion_percentage,
                'updated_at': datetime.now().isoformat()
            }
            
            self.save_progress(student_id, progress)
            logger.info(f"Updated completion for student {student_id}, topic {topic}")
        except Exception as e:
            logger.error(f"Error updating completion: {str(e)}")
            raise
    
    def record_quiz_attempt(self, student_id: str, question_id: str, score: float, is_correct: bool):
        try:
            progress = self.load_progress(student_id)
            
            if 'quiz_attempts' not in progress:
                progress['quiz_attempts'] = []
            
            attempt = {
                'question_id': question_id,
                'score': score,
                'is_correct': is_correct,
                'timestamp': datetime.now().isoformat()
            }
            
            progress['quiz_attempts'].append(attempt)
            self.save_progress(student_id, progress)
            logger.info(f"Recorded quiz attempt for student {student_id}")
        except Exception as e:
            logger.error(f"Error recording quiz attempt: {str(e)}")
            raise
    
    def get_weak_topics(self, student_id: str, threshold: float = 0.6) -> list:
        try:
            progress = self.load_progress(student_id)
            weak_topics = []
            
            if 'topics' in progress:
                for topic, data in progress['topics'].items():
                    if data.get('completion', 0) < threshold:
                        weak_topics.append(topic)
            
            return weak_topics
        except Exception as e:
            logger.error(f"Error getting weak topics: {str(e)}")
            raise
    
    def get_average_score(self, student_id: str) -> float:
        try:
            progress = self.load_progress(student_id)
            
            if 'quiz_attempts' not in progress or not progress['quiz_attempts']:
                return 0.0
            
            scores = [attempt['score'] for attempt in progress['quiz_attempts']]
            return sum(scores) / len(scores)
        except Exception as e:
            logger.error(f"Error calculating average score: {str(e)}")
            raise

# Initialize global progress tracker
progress_tracker = ProgressTracker()
