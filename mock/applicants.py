def get_mock_applicants():
    return [
        {
            "id": "APP001",
            "name": "Rahul Sharma",
            "email": "rahul@gmail.com",
            "skills": ["Python", "LangChain", "FastAPI", "Machine Learning"],
            "experience_years": 2,
            "education": "B.Tech Computer Science - IIT Delhi",
            "projects": [
                "Built a RAG chatbot using LangChain and OpenAI",
                "Deployed ML models on AWS using FastAPI"
            ],
            "cover_letter": "I am passionate about AI agents and have hands-on experience building LLM applications."
        },
        {
            "id": "APP002",
            "name": "Priya Patel",
            "email": "priya@gmail.com",
            "skills": ["Python", "TensorFlow", "Django", "NLP"],
            "experience_years": 1,
            "education": "B.Tech AI - NIT Surat",
            "projects": [
                "NLP sentiment analysis tool",
                "Image classification using CNN"
            ],
            "cover_letter": "I love working with NLP and deep learning models."
        },
        {
            "id": "APP003",
            "name": "Amit Kumar",
            "email": "amit@gmail.com",
            "skills": ["JavaScript", "React", "Node.js"],
            "experience_years": 3,
            "education": "B.Tech - VIT Vellore",
            "projects": [
                "E-commerce website",
                "Chat application using Socket.io"
            ],
            "cover_letter": "I am a full stack developer looking to transition into AI."
        },
        {
            "id": "APP004",
            "name": "Sneha Reddy",
            "email": "sneha@gmail.com",
            "skills": ["Python", "LangGraph", "LangChain", "Groq", "Supabase"],
            "experience_years": 2,
            "education": "M.Tech AI - BITS Pilani",
            "projects": [
                "Built autonomous AI agent using LangGraph",
                "Created hiring automation tool for startup"
            ],
            "cover_letter": "I have directly built AI agent pipelines using LangGraph and LangChain."
        },
        {
            "id": "APP005",
            "name": "Vikram Singh",
            "email": "vikram@gmail.com",
            "skills": ["Python", "OpenAI", "FastAPI", "Docker"],
            "experience_years": 4,
            "education": "B.Tech - Delhi University",
            "projects": [
                "GPT-4 powered customer support bot",
                "Deployed AI microservices using Docker"
            ],
            "cover_letter": "I have production experience deploying AI agents at scale."
        }
    ]

JOB_DESCRIPTION = """
Role: AI Agent Developer at GenoTek
Requirements:
- Strong Python skills
- Experience with LLMs and AI agents (LangChain, LangGraph)
- API integration experience
- Knowledge of vector databases or Supabase
- Ability to build autonomous systems
- Bonus: experience with hiring tech or HR automation
"""