import plotly.graph_objects as go
import plotly.express as px
from src.utils.progress_tracker import progress_tracker
from src.utils.logger import setup_logger
import pandas as pd

logger = setup_logger(__name__)

class AnalyticsDashboard:
    def __init__(self):
        logger.info("AnalyticsDashboard initialized")
    
    def plot_progress_over_time(self, student_id: str):
        try:
            progress = progress_tracker.load_progress(student_id)
            
            if 'quiz_attempts' not in progress or not progress['quiz_attempts']:
                logger.warning(f"No quiz attempts found for student {student_id}")
                return None
            
            attempts = progress['quiz_attempts']
            df = pd.DataFrame(attempts)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df['timestamp'],
                y=df['score'],
                mode='lines+markers',
                name='Score',
                line=dict(color='#1f77b4', width=2),
                marker=dict(size=8)
            ))
            
            fig.update_layout(
                title='Progress Over Time',
                xaxis_title='Date',
                yaxis_title='Score',
                hovermode='x unified',
                template='plotly_white'
            )
            
            logger.info("Progress chart generated")
            return fig
        except Exception as e:
            logger.error(f"Error plotting progress: {str(e)}")
            raise
    
    def plot_topic_completion(self, student_id: str):
        try:
            progress = progress_tracker.load_progress(student_id)
            
            if 'topics' not in progress or not progress['topics']:
                logger.warning(f"No topic data found for student {student_id}")
                return None
            
            topics = list(progress['topics'].keys())
            completions = [progress['topics'][t].get('completion', 0) for t in topics]
            
            fig = go.Figure(data=[
                go.Bar(
                    x=topics,
                    y=completions,
                    marker_color='#2ca02c'
                )
            ])
            
            fig.update_layout(
                title='Topic Completion Status',
                xaxis_title='Topics',
                yaxis_title='Completion %',
                template='plotly_white'
            )
            
            logger.info("Topic completion chart generated")
            return fig
        except Exception as e:
            logger.error(f"Error plotting topic completion: {str(e)}")
            raise
    
    def plot_performance_distribution(self, student_id: str):
        try:
            progress = progress_tracker.load_progress(student_id)
            
            if 'quiz_attempts' not in progress or not progress['quiz_attempts']:
                logger.warning(f"No quiz attempts found for student {student_id}")
                return None
            
            attempts = progress['quiz_attempts']
            scores = [a['score'] for a in attempts]
            
            fig = go.Figure(data=[
                go.Histogram(
                    x=scores,
                    nbinsx=10,
                    marker_color='#ff7f0e'
                )
            ])
            
            fig.update_layout(
                title='Score Distribution',
                xaxis_title='Score',
                yaxis_title='Frequency',
                template='plotly_white'
            )
            
            logger.info("Performance distribution chart generated")
            return fig
        except Exception as e:
            logger.error(f"Error plotting performance distribution: {str(e)}")
            raise
    
    def get_summary_stats(self, student_id: str) -> dict:
        try:
            progress = progress_tracker.load_progress(student_id)
            
            stats = {
                'total_attempts': len(progress.get('quiz_attempts', [])),
                'average_score': progress_tracker.get_average_score(student_id),
                'weak_topics': progress_tracker.get_weak_topics(student_id),
                'topics_studied': len(progress.get('topics', {})),
            }
            
            if progress.get('quiz_attempts'):
                correct = sum(1 for a in progress['quiz_attempts'] if a['is_correct'])
                stats['accuracy'] = (correct / len(progress['quiz_attempts'])) * 100
            else:
                stats['accuracy'] = 0
            
            logger.info(f"Summary stats generated for student {student_id}")
            return stats
        except Exception as e:
            logger.error(f"Error generating summary stats: {str(e)}")
            raise

# Initialize global analytics dashboard
analytics_dashboard = AnalyticsDashboard()
