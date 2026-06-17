"""
Seed the database with sample questions and badges
Run with: python seed_database.py
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent))

from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from app.models.question import Question, Answer
from app.models.badge import Badge

# Create tables
Base.metadata.create_all(bind=engine)

def seed_badges():
    """Create achievement badges"""
    db = SessionLocal()
    
    badges = [
        {
            "name": "First Quiz",
            "description": "Complete your first quiz",
            "icon_emoji": "🎓",
            "requirement_type": "points",
            "requirement_value": 10
        },
        {
            "name": "Week Warrior",
            "description": "Maintain a 7-day streak",
            "icon_emoji": "🔥",
            "requirement_type": "streak",
            "requirement_value": 7
        },
        {
            "name": "Point Collector",
            "description": "Earn 1,000 points",
            "icon_emoji": "⭐",
            "requirement_type": "points",
            "requirement_value": 1000
        },
        {
            "name": "Month Master",
            "description": "Maintain a 30-day streak",
            "icon_emoji": "💎",
            "requirement_type": "streak",
            "requirement_value": 30
        },
        {
            "name": "10K Club",
            "description": "Earn 10,000 points",
            "icon_emoji": "🌟",
            "requirement_type": "points",
            "requirement_value": 10000
        },
        {
            "name": "Century Club",
            "description": "Maintain a 100-day streak",
            "icon_emoji": "🏆",
            "requirement_type": "longest_streak",
            "requirement_value": 100
        }
    ]
    
    for badge_data in badges:
        badge = Badge(**badge_data)
        db.add(badge)
    
    db.commit()
    print(f"✅ Created {len(badges)} badges")
    db.close()


def seed_questions():
    """Create sample quiz questions"""
    db = SessionLocal()
    
    questions_data = [
        # Watson AI Questions
        {
            "question_text": "What is Watson Assistant primarily used for?",
            "category": "Watson AI",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Image recognition", "is_correct": False, "explanation": "Watson Assistant is not for image recognition."},
                {"answer_text": "Building conversational AI chatbots", "is_correct": True, "explanation": "Correct! Watson Assistant is IBM's platform for building AI-powered chatbots and virtual assistants."},
                {"answer_text": "Data visualization", "is_correct": False, "explanation": "Data visualization is handled by other tools like Cognos."},
                {"answer_text": "Network security", "is_correct": False, "explanation": "Network security is handled by IBM Security products."}
            ]
        },
        {
            "question_text": "Which Watson service analyzes text for sentiment, emotion, and entities?",
            "category": "Watson AI",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Watson Discovery", "is_correct": False, "explanation": "Watson Discovery is for document search and analysis."},
                {"answer_text": "Watson Speech to Text", "is_correct": False, "explanation": "Watson Speech to Text converts audio to text."},
                {"answer_text": "Watson Natural Language Understanding", "is_correct": True, "explanation": "Correct! Watson NLU analyzes text for sentiment, emotion, entities, and more."},
                {"answer_text": "Watson Assistant", "is_correct": False, "explanation": "Watson Assistant is for building chatbots."}
            ]
        },
        {
            "question_text": "What is the primary purpose of Watson Discovery?",
            "category": "Watson AI",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Building chatbots", "is_correct": False, "explanation": "Chatbots are built with Watson Assistant."},
                {"answer_text": "Searching and analyzing large volumes of unstructured data", "is_correct": True, "explanation": "Correct! Watson Discovery uses AI to search and analyze documents and unstructured data."},
                {"answer_text": "Converting speech to text", "is_correct": False, "explanation": "That's Watson Speech to Text."},
                {"answer_text": "Image classification", "is_correct": False, "explanation": "Image classification is done with Watson Visual Recognition."}
            ]
        },
        {
            "question_text": "Which Watson service would you use to build a custom machine learning model without coding?",
            "category": "Watson AI",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "Watson Studio", "is_correct": False, "explanation": "Watson Studio requires coding for full control."},
                {"answer_text": "Watson Machine Learning", "is_correct": False, "explanation": "Watson Machine Learning deploys models but doesn't auto-build them."},
                {"answer_text": "AutoAI", "is_correct": True, "explanation": "Correct! AutoAI automates the machine learning pipeline without requiring code."},
                {"answer_text": "Watson Knowledge Catalog", "is_correct": False, "explanation": "Watson Knowledge Catalog is for data governance."}
            ]
        },
        
        # Cloud & Infrastructure Questions
        {
            "question_text": "What is Red Hat OpenShift?",
            "category": "Cloud & Infrastructure",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "A database management system", "is_correct": False, "explanation": "OpenShift is not a database system."},
                {"answer_text": "A Kubernetes-based container platform", "is_correct": True, "explanation": "Correct! OpenShift is an enterprise Kubernetes platform for container orchestration."},
                {"answer_text": "A cloud storage service", "is_correct": False, "explanation": "Cloud storage is a different service."},
                {"answer_text": "A security tool", "is_correct": False, "explanation": "While it has security features, it's primarily a container platform."}
            ]
        },
        {
            "question_text": "What does IBM Cloud Pak for Data provide?",
            "category": "Cloud & Infrastructure",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Only data storage", "is_correct": False, "explanation": "It provides much more than just storage."},
                {"answer_text": "A unified platform for data and AI", "is_correct": True, "explanation": "Correct! Cloud Pak for Data integrates data management, analytics, and AI capabilities."},
                {"answer_text": "Email services", "is_correct": False, "explanation": "It's not an email service."},
                {"answer_text": "Network monitoring", "is_correct": False, "explanation": "Network monitoring is a different service."}
            ]
        },
        
        # Security Questions
        {
            "question_text": "What is IBM QRadar primarily used for?",
            "category": "Security",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Data backup", "is_correct": False, "explanation": "QRadar is not a backup solution."},
                {"answer_text": "Security information and event management (SIEM)", "is_correct": True, "explanation": "Correct! QRadar is IBM's SIEM platform for threat detection and response."},
                {"answer_text": "Email filtering", "is_correct": False, "explanation": "Email filtering is a different security function."},
                {"answer_text": "Password management", "is_correct": False, "explanation": "Password management is handled by other tools."}
            ]
        },
        {
            "question_text": "What does IBM Guardium protect?",
            "category": "Security",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Network infrastructure", "is_correct": False, "explanation": "Guardium focuses on data, not network infrastructure."},
                {"answer_text": "Databases and sensitive data", "is_correct": True, "explanation": "Correct! Guardium provides data security and compliance for databases."},
                {"answer_text": "Email servers", "is_correct": False, "explanation": "Email security is a different product."},
                {"answer_text": "Mobile devices", "is_correct": False, "explanation": "Mobile device management is a different solution."}
            ]
        },
        
        # Data & Analytics Questions
        {
            "question_text": "What is IBM Db2?",
            "category": "Data & Analytics",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "A spreadsheet application", "is_correct": False, "explanation": "Db2 is not a spreadsheet."},
                {"answer_text": "A relational database management system", "is_correct": True, "explanation": "Correct! Db2 is IBM's enterprise-grade relational database."},
                {"answer_text": "A data visualization tool", "is_correct": False, "explanation": "Data visualization is done with tools like Cognos."},
                {"answer_text": "A cloud storage service", "is_correct": False, "explanation": "Db2 is a database, not storage."}
            ]
        },
        {
            "question_text": "What is IBM Cognos Analytics used for?",
            "category": "Data & Analytics",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Database management", "is_correct": False, "explanation": "Database management is done with Db2."},
                {"answer_text": "Business intelligence and reporting", "is_correct": True, "explanation": "Correct! Cognos Analytics is IBM's BI platform for reporting and dashboards."},
                {"answer_text": "Email marketing", "is_correct": False, "explanation": "Email marketing is a different solution."},
                {"answer_text": "Network monitoring", "is_correct": False, "explanation": "Network monitoring is a different tool."}
            ]
        },
        
        # Industry Solutions
        {
            "question_text": "Which industry does IBM have specialized solutions for?",
            "category": "Industry Solutions",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Only technology companies", "is_correct": False, "explanation": "IBM serves many industries."},
                {"answer_text": "Banking, Healthcare, and Retail", "is_correct": True, "explanation": "Correct! IBM has specialized solutions for banking, healthcare, retail, and many other industries."},
                {"answer_text": "Only government", "is_correct": False, "explanation": "IBM serves government but also many other sectors."},
                {"answer_text": "Only manufacturing", "is_correct": False, "explanation": "IBM serves manufacturing and many other industries."}
            ]
        },
        {
            "question_text": "What is a key benefit of IBM's industry-specific solutions?",
            "category": "Industry Solutions",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "They are one-size-fits-all", "is_correct": False, "explanation": "Industry solutions are tailored, not generic."},
                {"answer_text": "Pre-built capabilities for industry-specific challenges", "is_correct": True, "explanation": "Correct! Industry solutions come with pre-built features for specific industry needs."},
                {"answer_text": "They only work on-premises", "is_correct": False, "explanation": "IBM solutions work both on-premises and in the cloud."},
                {"answer_text": "They require no customization", "is_correct": False, "explanation": "Solutions can be customized to specific needs."}
            ]
        }
    ]
    
    for q_data in questions_data:
        answers_data = q_data.pop("answers")
        question = Question(**q_data)
        db.add(question)
        db.flush()  # Get the question ID
        
        for a_data in answers_data:
            answer = Answer(question_id=question.id, **a_data)
            db.add(answer)
    
    db.commit()
    print(f"✅ Created {len(questions_data)} questions with answers")
    db.close()


if __name__ == "__main__":
    print("🌱 Seeding database...")
    print()
    
    try:
        seed_badges()
        seed_questions()
        print()
        print("✅ Database seeded successfully!")
        print()
        print("You can now:")
        print("1. Start the API: uvicorn app.main:app --reload")
        print("2. Visit http://localhost:8000/docs to test the API")
        print("3. Register a user and start taking quizzes!")
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        import traceback
        traceback.print_exc()

# Made with Bob
