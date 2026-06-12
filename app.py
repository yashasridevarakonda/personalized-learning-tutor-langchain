import streamlit as st
import os
from datetime import datetime
from src.models.student import StudentProfile
from src.chains.curriculum_generator import curriculum_generator
from src.chains.resource_recommender import resource_recommender
from src.chains.practice_generator import practice_generator
from src.chains.tutor_chat import get_or_create_tutor_chat
from src.chains.motivation_system import motivation_system
from src.utils.progress_tracker import progress_tracker
from src.utils.analytics import analytics_dashboard
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="Personalized Learning Tutor",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'student_id' not in st.session_state:
    st.session_state.student_id = None
if 'student_name' not in st.session_state:
    st.session_state.student_name = None
if 'topic' not in st.session_state:
    st.session_state.topic = None
if 'messages' not in st.session_state:
    st.session_state.messages = []

def main():
    st.title("📚 Personalized Learning Tutor System")
    st.markdown("---")
    
    # Sidebar for navigation
    with st.sidebar:
        st.header("🎯 Navigation")
        page = st.radio(
            "Select a page:",
            ["Home", "Student Profile", "Curriculum", "Resources", "Practice", "Chat", "Analytics"]
        )
    
    # Page routing
    if page == "Home":
        show_home()
    elif page == "Student Profile":
        show_student_profile()
    elif page == "Curriculum":
        show_curriculum()
    elif page == "Resources":
        show_resources()
    elif page == "Practice":
        show_practice()
    elif page == "Chat":
        show_chat()
    elif page == "Analytics":
        show_analytics()

def show_home():
    st.header("Welcome to Personalized Learning Tutor 🎓")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Features
        - 📋 Create personalized learning profiles
        - 📚 Generate adaptive curricula
        - 🔍 Get resource recommendations
        - ✍️ Practice with adaptive questions
        - 💬 Chat with your AI tutor
        - 📊 Track your progress
        - 🏆 Earn badges and maintain streaks
        """)
    
    with col2:
        st.markdown("""
        ### How to Get Started
        1. Create your student profile
        2. Set your learning goals
        3. Generate a personalized curriculum
        4. Explore recommended resources
        5. Practice with adaptive questions
        6. Chat with your tutor
        7. Track your progress
        """)
    
    st.markdown("---")
    st.info("👈 Use the sidebar to navigate through different sections!")

def show_student_profile():
    st.header("👤 Student Profile")
    
    with st.form("student_profile_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            student_id = st.text_input("Student ID", value=st.session_state.student_id or "")
            name = st.text_input("Full Name", value=st.session_state.student_name or "")
            topic = st.text_input("Learning Topic", value=st.session_state.topic or "")
        
        with col2:
            skill_level = st.selectbox(
                "Current Skill Level",
                ["Beginner", "Intermediate", "Advanced"]
            )
            learning_goal = st.text_area("Learning Goal", height=100)
            timeline = st.selectbox(
                "Learning Timeline",
                ["1 week", "2 weeks", "1 month", "3 months", "6 months"]
            )
        
        learning_style = st.selectbox(
            "Preferred Learning Style",
            ["Visual", "Auditory", "Reading/Writing", "Kinesthetic"]
        )
        
        submitted = st.form_submit_button("Save Profile")
        
        if submitted:
            if student_id and name and topic:
                st.session_state.student_id = student_id
                st.session_state.student_name = name
                st.session_state.topic = topic
                
                profile = {
                    "student_id": student_id,
                    "name": name,
                    "topic": topic,
                    "skill_level": skill_level,
                    "learning_goal": learning_goal,
                    "timeline": timeline,
                    "learning_style": learning_style,
                    "created_at": datetime.now().isoformat()
                }
                
                progress_tracker.save_progress(student_id, profile)
                st.success("✅ Profile saved successfully!")
                logger.info(f"Profile created for student {student_id}")
            else:
                st.error("❌ Please fill in all required fields!")

def show_curriculum():
    st.header("📚 Personalized Curriculum")
    
    if not st.session_state.student_id:
        st.warning("⚠️ Please create a student profile first!")
        return
    
    if st.button("Generate Curriculum"):
        with st.spinner("Generating your personalized curriculum..."):
            try:
                curriculum = curriculum_generator.generate_curriculum(
                    topic=st.session_state.topic,
                    skill_level="Intermediate",
                    learning_goal="Master the fundamentals",
                    timeline="1 month"
                )
                st.markdown(curriculum)
                logger.info(f"Curriculum generated for student {st.session_state.student_id}")
            except Exception as e:
                st.error(f"❌ Error generating curriculum: {str(e)}")
                logger.error(f"Error: {str(e)}")

def show_resources():
    st.header("🔍 Resource Recommendations")
    
    if not st.session_state.student_id:
        st.warning("⚠️ Please create a student profile first!")
        return
    
    if st.button("Get Resource Recommendations"):
        with st.spinner("Finding the best resources for you..."):
            try:
                resources = resource_recommender.recommend_resources(
                    topic=st.session_state.topic,
                    skill_level="Intermediate"
                )
                st.markdown(resources)
                logger.info(f"Resources recommended for student {st.session_state.student_id}")
            except Exception as e:
                st.error(f"❌ Error getting resources: {str(e)}")
                logger.error(f"Error: {str(e)}")

def show_practice():
    st.header("✍️ Practice Questions")
    
    if not st.session_state.student_id:
        st.warning("⚠️ Please create a student profile first!")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        question_type = st.selectbox(
            "Question Type",
            ["MCQ", "Coding", "Theory"]
        )
    
    with col2:
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Easy", "Medium", "Hard"]
        )
    
    if st.button("Generate Practice Question"):
        with st.spinner("Generating a practice question..."):
            try:
                question = practice_generator.generate_question(
                    topic=st.session_state.topic,
                    difficulty=difficulty.lower(),
                    question_type=question_type.lower()
                )
                st.markdown(question)
                
                # Record attempt
                user_answer = st.text_input("Your Answer:")
                if user_answer:
                    progress_tracker.record_quiz_attempt(
                        st.session_state.student_id,
                        f"q_{datetime.now().timestamp()}",
                        score=75.0,
                        is_correct=True
                    )
                    st.success("✅ Answer recorded!")
                
                logger.info(f"Practice question generated for student {st.session_state.student_id}")
            except Exception as e:
                st.error(f"❌ Error generating question: {str(e)}")
                logger.error(f"Error: {str(e)}")

def show_chat():
    st.header("💬 Chat with Your Tutor")
    
    if not st.session_state.student_id:
        st.warning("⚠️ Please create a student profile first!")
        return
    
    # Get or create tutor chat
    tutor = get_or_create_tutor_chat(st.session_state.student_id)
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    user_input = st.chat_input("Ask your tutor a question...")
    
    if user_input:
        # Add user message to display
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Get tutor response
        with st.spinner("Tutor is thinking..."):
            try:
                response = tutor.chat(user_input)
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                with st.chat_message("assistant"):
                    st.markdown(response)
                
                logger.info(f"Chat message processed for student {st.session_state.student_id}")
            except Exception as e:
                st.error(f"❌ Error getting response: {str(e)}")
                logger.error(f"Error: {str(e)}")

def show_analytics():
    st.header("📊 Analytics Dashboard")
    
    if not st.session_state.student_id:
        st.warning("⚠️ Please create a student profile first!")
        return
    
    # Get summary statistics
    try:
        stats = analytics_dashboard.get_summary_stats(st.session_state.student_id)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Attempts", stats['total_attempts'])
        
        with col2:
            st.metric("Average Score", f"{stats['average_score']:.1f}%")
        
        with col3:
            st.metric("Accuracy", f"{stats['accuracy']:.1f}%")
        
        with col4:
            st.metric("Topics Studied", stats['topics_studied'])
        
        st.markdown("---")
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            progress_fig = analytics_dashboard.plot_progress_over_time(st.session_state.student_id)
            if progress_fig:
                st.plotly_chart(progress_fig, use_container_width=True)
        
        with col2:
            completion_fig = analytics_dashboard.plot_topic_completion(st.session_state.student_id)
            if completion_fig:
                st.plotly_chart(completion_fig, use_container_width=True)
        
        # Performance distribution
        perf_fig = analytics_dashboard.plot_performance_distribution(st.session_state.student_id)
        if perf_fig:
            st.plotly_chart(perf_fig, use_container_width=True)
        
        # Weak topics
        if stats['weak_topics']:
            st.warning(f"⚠️ Topics needing improvement: {', '.join(stats['weak_topics'])}")
        
        logger.info(f"Analytics displayed for student {st.session_state.student_id}")
    except Exception as e:
        st.error(f"❌ Error loading analytics: {str(e)}")
        logger.error(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
