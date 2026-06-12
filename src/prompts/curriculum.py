from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage

# Curriculum Generation Prompt
CURRICULUM_PROMPT = PromptTemplate(
    input_variables=["topic", "skill_level", "learning_goal", "timeline"],
    template="""Generate a comprehensive learning roadmap for the following:

Topic: {topic}
Current Skill Level: {skill_level}
Learning Goal: {learning_goal}
Timeline: {timeline}

Please provide:
1. Learning Roadmap (main topics to cover)
2. Daily Schedule (recommended study hours)
3. Weekly Objectives (what to achieve each week)
4. Milestones (key checkpoints)
5. Estimated time for each module

Format the response as a structured plan."""
)

# Resource Recommendation Prompt
RESOURCE_RECOMMENDATION_PROMPT = PromptTemplate(
    input_variables=["topic", "skill_level", "learning_style"],
    template="""Recommend learning resources for:

Topic: {topic}
Skill Level: {skill_level}
Preferred Learning Style: {learning_style}

Suggest:
1. Documentation links
2. YouTube channels/videos
3. Articles and blogs
4. Practice platforms
5. Mini projects

Provide specific recommendations with brief descriptions."""
)

# Practice Question Generation Prompt
PRACTICE_QUESTION_PROMPT = PromptTemplate(
    input_variables=["topic", "difficulty", "question_type"],
    template="""Generate a {question_type} question about {topic} at {difficulty} level.

For MCQ: Provide 4 options and mark the correct answer.
For Coding: Provide a problem statement and expected output.
For Theory: Provide a conceptual question.

Also provide a detailed explanation of the answer."""
)

# Progress Analysis Prompt
PROGRESS_ANALYSIS_PROMPT = PromptTemplate(
    input_variables=["completion_percentage", "weak_topics", "time_spent"],
    template="""Analyze the student's learning progress:

Completion: {completion_percentage}%
Weak Topics: {weak_topics}
Time Spent: {time_spent} minutes

Provide:
1. Strengths identified
2. Areas needing improvement
3. Personalized recommendations
4. Next steps for learning"""
)

# Motivation Prompt
MOTIVATION_PROMPT = PromptTemplate(
    input_variables=["student_name", "progress", "streak"],
    template="""Generate motivational feedback for {student_name}:

Current Progress: {progress}%
Learning Streak: {streak} days

Create an encouraging message that:
1. Acknowledges their progress
2. Highlights their achievements
3. Suggests next steps
4. Provides motivation to continue"""
)

# Chat Tutor Prompt
CHAT_TUTOR_SYSTEM_PROMPT = """You are an expert personalized learning tutor. Your role is to:

1. Answer student questions clearly and concisely
2. Provide examples and analogies when needed
3. Adapt explanations to the student's skill level
4. Identify misconceptions and correct them
5. Suggest related topics to explore
6. Track the student's understanding
7. Provide encouragement and support

Always:
- Be patient and encouraging
- Use simple language for beginners
- Provide detailed explanations for advanced learners
- Ask clarifying questions when needed
- Remember previous conversations
- Suggest practice problems when appropriate"""

CHAT_TUTOR_PROMPT = ChatPromptTemplate.from_messages([
    SystemMessage(content=CHAT_TUTOR_SYSTEM_PROMPT),
    HumanMessage(content="{question}")
])
