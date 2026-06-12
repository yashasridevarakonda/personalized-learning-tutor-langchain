# Personalized Learning Tutor System 📚

A production-ready AI-powered learning platform built with LangChain, Streamlit, and Qdrant. This system creates personalized learning experiences by generating adaptive curricula, recommending resources, tracking progress, and providing intelligent tutoring through conversational AI.

## 🎯 Features

### Core Capabilities
- **Student Profile Management**: Collect and store student information, learning goals, and preferences
- **Curriculum Generator**: Generate personalized learning roadmaps using LLM
- **Resource Recommendation Engine**: RAG-based system to recommend learning materials
- **Practice Question Generator**: Adaptive question generation with multiple difficulty levels
- **Progress Tracking**: Comprehensive tracking of student progress and performance
- **Personalized Tutor Chat**: Conversational AI tutor with memory and context awareness
- **Analytics Dashboard**: Visual analytics with Plotly for progress monitoring
- **Motivation System**: Streak tracking, badges, and encouragement

### Advanced Features
- **Conversation Memory**: Buffer and summary-based memory management
- **Retrieval-Augmented Generation (RAG)**: Resource recommendations from vector database
- **Adaptive Difficulty**: Questions adjust based on student performance
- **Multi-LLM Support**: Easy switching between Ollama, OpenAI, and Gemini
- **Modular Architecture**: Clean separation of concerns with dedicated modules

## 🏗️ Architecture

```
personalized-learning-tutor-langchain/
├── src/
│   ├── chains/                 # LangChain chains and agents
│   │   ├── curriculum_generator.py
│   │   ├── resource_recommender.py
│   │   ├── practice_generator.py
│   │   ├── tutor_chat.py
│   │   └── motivation_system.py
│   ├── vector_store/           # Qdrant integration
│   │   └── qdrant_init.py
│   ├── prompts/                # LangChain prompt templates
│   │   └── curriculum.py
│   ├── memory/                 # Conversation memory management
│   │   └── conversation_memory.py
│   ├── models/                 # Pydantic models
│   │   └── student.py
│   ├── utils/                  # Utility functions
│   │   ├── logger.py
│   │   ├── llm_init.py
│   │   ├── progress_tracker.py
│   │   └── analytics.py
│   └── config.py               # Configuration management
├── app.py                      # Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Ollama (or OpenAI/Gemini API keys)
- Qdrant (local or cloud)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yashasridevarakonda/personalized-learning-tutor-langchain.git
   cd personalized-learning-tutor-langchain
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```env
# LLM Configuration
LLM_PROVIDER=ollama  # Options: ollama, openai, gemini
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3

# OpenAI Configuration (if using OpenAI)
OPENAI_API_KEY=your-openai-api-key

# Google Generative AI Configuration (if using Gemini)
GOOGLE_API_KEY=your-google-api-key

# Qdrant Vector Database
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your-qdrant-api-key
QDRANT_COLLECTION_NAME=learning_resources

# Application Settings
DEBUG=False
LOG_LEVEL=INFO
MAX_TOKENS=2000
TEMPERATURE=0.7
TOP_P=0.9
```

### Setting Up Ollama

```bash
# Install Ollama from https://ollama.ai
# Pull a model
ollama pull llama3
ollama pull nomic-embed-text

# Run Ollama (it runs on http://localhost:11434 by default)
ollama serve
```

### Setting Up Qdrant

**Local Qdrant:**
```bash
docker run -p 6333:6333 qdrant/qdrant:latest
```

**Qdrant Cloud:**
- Sign up at https://qdrant.tech/
- Create a cluster
- Update `.env` with your URL and API key

## 📖 Usage

### 1. Create Student Profile
- Navigate to "Student Profile" page
- Enter your details (name, topic, skill level, learning goal, timeline, learning style)
- Save your profile

### 2. Generate Curriculum
- Go to "Curriculum" page
- Click "Generate Curriculum"
- Review your personalized learning roadmap

### 3. Get Resource Recommendations
- Navigate to "Resources" page
- Get AI-recommended learning materials based on your profile
- Resources are retrieved from the vector database

### 4. Practice Questions
- Go to "Practice" page
- Select question type (MCQ, Coding, Theory) and difficulty
- Answer questions and get feedback
- Progress is automatically tracked

### 5. Chat with Tutor
- Navigate to "Chat" page
- Ask questions about your learning topic
- The tutor remembers your conversation history
- Get personalized explanations and guidance

### 6. View Analytics
- Go to "Analytics" page
- See your progress over time
- View topic completion status
- Check performance distribution
- Identify weak areas

## 🔧 LangChain Components Used

- **PromptTemplate**: Structured prompts for curriculum, resources, and questions
- **ChatPromptTemplate**: Multi-message prompts for chat interactions
- **LLMChain**: Chains for curriculum generation and practice questions
- **RetrievalQA**: RAG chain for resource recommendations
- **ConversationChain**: Stateful chat with memory
- **ConversationBufferMemory**: Stores full conversation history
- **ConversationSummaryMemory**: Summarizes conversation history
- **QdrantVectorStore**: Vector storage and retrieval
- **RecursiveCharacterTextSplitter**: Text chunking for embeddings
- **StrOutputParser**: Parsing LLM outputs

## 📊 Data Models

### StudentProfile
```python
{
    "student_id": str,
    "name": str,
    "topic": str,
    "skill_level": str,  # beginner, intermediate, advanced
    "learning_goal": str,
    "timeline": str,
    "preferred_learning_style": str,
    "created_at": datetime
}
```

### LearningProgress
```python
{
    "student_id": str,
    "topic": str,
    "completion_percentage": float,
    "scores": list[float],
    "weak_topics": list[str],
    "time_spent_minutes": int,
    "last_updated": datetime
}
```

## 🎓 Learning Flow

```
User Input
    ↓
Student Profile Creation
    ↓
Curriculum Generation
    ↓
Resource Recommendation (RAG)
    ↓
Practice Questions (Adaptive)
    ↓
Progress Tracking
    ↓
Personalized Chat Tutor
    ↓
Analytics & Insights
    ↓
Motivation & Badges
```

## 🔄 Workflow Example

1. **Student creates profile**: "I want to learn Python in 1 month, intermediate level"
2. **System generates curriculum**: Weekly breakdown with daily topics
3. **Resources recommended**: Links to tutorials, documentation, YouTube videos
4. **Practice questions generated**: Adaptive MCQs based on curriculum
5. **Student answers questions**: Scores tracked, weak areas identified
6. **Chat with tutor**: "Explain list comprehensions" → Personalized explanation
7. **Analytics show progress**: 60% completion, 75% average score
8. **Motivation system**: Streak tracking, badges for milestones

## 📈 Analytics Features

- **Progress Over Time**: Line chart showing score progression
- **Topic Completion**: Bar chart of completion percentage per topic
- **Performance Distribution**: Histogram of score distribution
- **Summary Statistics**: Total attempts, average score, accuracy, weak topics

## 🏆 Gamification

- **Streaks**: Track consecutive days of learning
- **Badges**: Earn badges for achievements
  - "First Steps": Complete first quiz
  - "Consistent Learner": 7-day streak
  - "Expert": 90%+ accuracy
  - "Marathon": 30-day streak

## 🐛 Error Handling

- Comprehensive logging to `logs/app.log`
- Graceful error messages in UI
- Fallback mechanisms for external services
- Connection retry logic

## 📝 Logging

Logs are stored in `logs/app.log` with the following format:
```
2024-01-15 10:30:45,123 - module_name - INFO - Message
```

Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL

## 🔐 Security Considerations

- API keys stored in `.env` (not committed to git)
- `.gitignore` prevents sensitive data leakage
- Input validation on all user inputs
- Secure session management in Streamlit

## 🚀 Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Docker Deployment
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

### Cloud Deployment (Streamlit Cloud)
1. Push to GitHub
2. Connect repository to Streamlit Cloud
3. Add secrets in Streamlit Cloud dashboard
4. Deploy!

## 🔄 Switching LLM Providers

### Use Ollama (Default)
```env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3
```

### Use OpenAI
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

### Use Google Gemini
```env
LLM_PROVIDER=gemini
GOOGLE_API_KEY=...
```

## 📚 Dependencies

| Package | Version | Purpose |
| --- | --- | --- |
| langchain | 0.1.20 | LLM orchestration |
| langchain-community | 0.0.38 | Community integrations |
| qdrant-client | 2.7.0 | Vector database |
| streamlit | 1.28.1 | Web UI |
| plotly | 5.18.0 | Analytics charts |
| pandas | 2.1.3 | Data manipulation |
| pydantic | 2.5.0 | Data validation |

See `requirements.txt` for complete list.

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Ollama Connection Error
- Ensure Ollama is running: `ollama serve`
- Check URL in `.env`: `OLLAMA_BASE_URL=http://localhost:11434`

### Qdrant Connection Error
- Ensure Qdrant is running (local or cloud)
- Verify URL and API key in `.env`

### Import Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Memory Issues
- Reduce `MAX_TOKENS` in `.env`
- Use `ConversationSummaryMemory` instead of `ConversationBufferMemory`

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review logs in `logs/app.log`

## 🎯 Future Enhancements

- [ ] Video content support
- [ ] Real-time collaboration
- [ ] Mobile app
- [ ] Advanced analytics
- [ ] Peer learning features
- [ ] Certification generation
- [ ] Integration with LMS platforms
- [ ] Multi-language support
- [ ] Voice interaction
- [ ] Adaptive learning paths

## 📖 Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Ollama Documentation](https://ollama.ai/)
- [Plotly Documentation](https://plotly.com/python/)

---

**Created with ❤️ by [yashasridevarakonda](https://github.com/yashasridevarakonda)**

**Last Updated**: June 2026
**Version**: 1.0.0
