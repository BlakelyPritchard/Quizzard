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
        },
        # Additional Watson AI Questions
        {
            "question_text": "What is IBM watsonx.ai?",
            "category": "Watson AI",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A chatbot builder", "is_correct": False, "explanation": "Chatbot building is Watson Assistant's purpose."},
                {"answer_text": "An enterprise AI studio for training and deploying foundation models", "is_correct": True, "explanation": "Correct! watsonx.ai is IBM's next-generation AI platform for foundation models and generative AI."},
                {"answer_text": "A database system", "is_correct": False, "explanation": "Database systems are handled by Db2."},
                {"answer_text": "A security tool", "is_correct": False, "explanation": "Security tools are separate products."}
            ]
        },
        {
            "question_text": "A customer asks about analyzing customer feedback from surveys and social media. Which Watson service helps?",
            "category": "Watson AI",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Watson Assistant", "is_correct": False, "explanation": "Watson Assistant is for chatbots, not text analysis."},
                {"answer_text": "Watson Natural Language Understanding", "is_correct": True, "explanation": "Correct! Watson NLU analyzes text for sentiment, emotions, and themes - perfect for feedback analysis."},
                {"answer_text": "Watson Speech to Text", "is_correct": False, "explanation": "Speech to Text is for audio transcription."},
                {"answer_text": "Watson Visual Recognition", "is_correct": False, "explanation": "Visual Recognition is for images."}
            ]
        },
        {
            "question_text": "Can Watson models be customized with company-specific data?",
            "category": "Watson AI",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "No, Watson models are fixed", "is_correct": False, "explanation": "Watson models can be customized."},
                {"answer_text": "Yes, through training with custom data and domain adaptation", "is_correct": True, "explanation": "Correct! Watson services can be trained on company-specific data for better accuracy."},
                {"answer_text": "Only IBM can customize Watson", "is_correct": False, "explanation": "Customers can customize Watson with their own data."},
                {"answer_text": "Customization requires buying source code", "is_correct": False, "explanation": "Customization is done through training, not source code access."}
            ]
        },
        {
            "question_text": "A company wants to add voice capabilities to their mobile app. Which Watson services would you recommend?",
            "category": "Watson AI",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Only Watson Assistant", "is_correct": False, "explanation": "Voice requires additional services beyond just Assistant."},
                {"answer_text": "Watson Speech to Text + Watson Assistant + Watson Text to Speech", "is_correct": True, "explanation": "Correct! This combination enables full voice interaction: listen, understand, and respond."},
                {"answer_text": "Only Watson Discovery", "is_correct": False, "explanation": "Watson Discovery is for document analysis, not voice."},
                {"answer_text": "Only Watson Visual Recognition", "is_correct": False, "explanation": "Visual Recognition is for images, not voice."}
            ]
        },
        
        # Additional Cloud & Infrastructure Questions
        {
            "question_text": "What is IBM Cloud Pak for Security?",
            "category": "Cloud & Infrastructure",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A firewall product", "is_correct": False, "explanation": "Cloud Pak for Security is more comprehensive than just a firewall."},
                {"answer_text": "A platform that connects security tools and provides unified threat management", "is_correct": True, "explanation": "Correct! Cloud Pak for Security integrates security tools and provides a unified view of threats."},
                {"answer_text": "An antivirus software", "is_correct": False, "explanation": "It's not just antivirus, it's a comprehensive security platform."},
                {"answer_text": "A backup solution", "is_correct": False, "explanation": "Backup is not its primary purpose."}
            ]
        },
        {
            "question_text": "What programming languages does OpenShift support?",
            "category": "Cloud & Infrastructure",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Only Java", "is_correct": False, "explanation": "OpenShift supports many languages beyond Java."},
                {"answer_text": "Java, Python, Node.js, Go, Ruby, PHP, .NET, and more", "is_correct": True, "explanation": "Correct! OpenShift is language-agnostic and supports all major programming languages."},
                {"answer_text": "Only Python", "is_correct": False, "explanation": "OpenShift supports many languages, not just Python."},
                {"answer_text": "Only compiled languages", "is_correct": False, "explanation": "OpenShift supports both compiled and interpreted languages."}
            ]
        },
        {
            "question_text": "What is IBM Cloud Satellite?",
            "category": "Cloud & Infrastructure",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "A space technology product", "is_correct": False, "explanation": "Despite the name, it's not about satellites in space."},
                {"answer_text": "A service that extends IBM Cloud to any location - on-premises, edge, or other clouds", "is_correct": True, "explanation": "Correct! Cloud Satellite brings IBM Cloud services to any location for consistent hybrid cloud."},
                {"answer_text": "A network monitoring tool", "is_correct": False, "explanation": "It's not primarily for network monitoring."},
                {"answer_text": "A data backup service", "is_correct": False, "explanation": "Backup is not its primary function."}
            ]
        },
        {
            "question_text": "What is the benefit of IBM's multi-cloud management approach?",
            "category": "Cloud & Infrastructure",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "It locks customers into IBM Cloud only", "is_correct": False, "explanation": "IBM's approach is the opposite - it enables multi-cloud flexibility."},
                {"answer_text": "Manage applications consistently across IBM Cloud, AWS, Azure, and Google Cloud", "is_correct": True, "explanation": "Correct! IBM's multi-cloud approach with OpenShift provides consistent management across clouds."},
                {"answer_text": "It eliminates the need for cloud services", "is_correct": False, "explanation": "Multi-cloud management still uses cloud services."},
                {"answer_text": "It only works with IBM products", "is_correct": False, "explanation": "IBM's approach works with third-party clouds and services."}
            ]
        },
        
        # Additional Security Questions
        {
            "question_text": "What is IBM Security Verify?",
            "category": "Security",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A firewall product", "is_correct": False, "explanation": "Security Verify is not a firewall."},
                {"answer_text": "An identity and access management (IAM) solution", "is_correct": True, "explanation": "Correct! Security Verify provides identity management, single sign-on, and multi-factor authentication."},
                {"answer_text": "A database security tool", "is_correct": False, "explanation": "Database security is Guardium's purpose."},
                {"answer_text": "A network scanner", "is_correct": False, "explanation": "Network scanning is a different function."}
            ]
        },
        {
            "question_text": "What does IBM Security MaaS360 manage?",
            "category": "Security",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Databases", "is_correct": False, "explanation": "MaaS360 is not for database management."},
                {"answer_text": "Mobile devices and endpoints", "is_correct": True, "explanation": "Correct! MaaS360 is IBM's unified endpoint management (UEM) solution for mobile devices."},
                {"answer_text": "Cloud servers", "is_correct": False, "explanation": "Cloud server management is a different service."},
                {"answer_text": "Email accounts", "is_correct": False, "explanation": "Email management is a different function."}
            ]
        },
        {
            "question_text": "What is the benefit of integrating QRadar with Watson AI?",
            "category": "Security",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "It makes QRadar free", "is_correct": False, "explanation": "Watson integration doesn't change pricing."},
                {"answer_text": "AI-powered threat detection and faster investigation with natural language queries", "is_correct": True, "explanation": "Correct! Watson AI enhances QRadar with intelligent threat detection and natural language investigation."},
                {"answer_text": "It eliminates all security threats", "is_correct": False, "explanation": "No solution can eliminate all threats, but AI improves detection."},
                {"answer_text": "It only works with IBM products", "is_correct": False, "explanation": "QRadar integrates with many third-party security tools."}
            ]
        },
        
        # Additional Data & Analytics Questions
        {
            "question_text": "What is IBM DataStage used for?",
            "category": "Data & Analytics",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Creating presentations", "is_correct": False, "explanation": "DataStage is not for presentations."},
                {"answer_text": "ETL (Extract, Transform, Load) and data integration", "is_correct": True, "explanation": "Correct! DataStage extracts data from sources, transforms it, and loads it into target systems."},
                {"answer_text": "Email management", "is_correct": False, "explanation": "Email management is not DataStage's purpose."},
                {"answer_text": "Web hosting", "is_correct": False, "explanation": "Web hosting is a different service."}
            ]
        },
        {
            "question_text": "What is IBM Planning Analytics?",
            "category": "Data & Analytics",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A project management tool", "is_correct": False, "explanation": "It's not primarily for project management."},
                {"answer_text": "An enterprise planning and budgeting solution powered by TM1", "is_correct": True, "explanation": "Correct! Planning Analytics helps organizations with financial planning, budgeting, and forecasting."},
                {"answer_text": "A calendar application", "is_correct": False, "explanation": "It's not a calendar application."},
                {"answer_text": "A CRM system", "is_correct": False, "explanation": "CRM is a different type of solution."}
            ]
        },
        {
            "question_text": "What is IBM SPSS used for?",
            "category": "Data & Analytics",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Statistical analysis and predictive modeling", "is_correct": True, "explanation": "Correct! SPSS is IBM's statistical analysis software used by researchers and data analysts."},
                {"answer_text": "Web development", "is_correct": False, "explanation": "SPSS is not for web development."},
                {"answer_text": "Email marketing", "is_correct": False, "explanation": "Email marketing is a different solution."},
                {"answer_text": "Network monitoring", "is_correct": False, "explanation": "Network monitoring is a different tool."}
            ]
        },
        
        # Sales Skills Questions
        {
            "question_text": "What should you do first when meeting a new customer?",
            "category": "Sales Skills",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Immediately present IBM products", "is_correct": False, "explanation": "Leading with products without understanding needs is ineffective."},
                {"answer_text": "Ask discovery questions to understand their challenges", "is_correct": True, "explanation": "Correct! Effective sales start with understanding the customer's business challenges and goals."},
                {"answer_text": "Talk about pricing", "is_correct": False, "explanation": "Pricing discussions should come after understanding value."},
                {"answer_text": "Show a demo", "is_correct": False, "explanation": "Demos are more effective after understanding customer needs."}
            ]
        },
        {
            "question_text": "A customer says 'IBM is too expensive.' What's the best response?",
            "category": "Sales Skills",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Offer an immediate discount", "is_correct": False, "explanation": "Immediate discounts undermine value and set bad precedent."},
                {"answer_text": "Discuss total cost of ownership and ROI, not just initial price", "is_correct": True, "explanation": "Correct! Address price objections by discussing TCO, ROI, and long-term value."},
                {"answer_text": "Agree and walk away", "is_correct": False, "explanation": "This gives up too easily without addressing the concern."},
                {"answer_text": "Criticize competitors", "is_correct": False, "explanation": "Criticizing competitors is unprofessional."}
            ]
        },
        {
            "question_text": "What's an effective way to move a deal forward?",
            "category": "Sales Skills",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Pressure the customer for immediate decision", "is_correct": False, "explanation": "Pressure tactics damage relationships."},
                {"answer_text": "Propose a pilot or proof of concept to demonstrate value", "is_correct": True, "explanation": "Correct! Pilots and POCs reduce customer risk and demonstrate value, creating momentum."},
                {"answer_text": "Send generic marketing materials", "is_correct": False, "explanation": "Generic materials don't move deals forward."},
                {"answer_text": "Wait for the customer to contact you", "is_correct": False, "explanation": "Passive waiting doesn't advance deals."}
            ]
        },
        {
            "question_text": "What is a good discovery question to ask a potential customer?",
            "category": "Sales Skills",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Do you want to buy IBM products?", "is_correct": False, "explanation": "This is too direct and doesn't uncover needs."},
                {"answer_text": "What are your biggest business challenges right now?", "is_correct": True, "explanation": "Correct! This open-ended question helps understand customer pain points and priorities."},
                {"answer_text": "How much is your budget?", "is_correct": False, "explanation": "Budget questions should come after establishing value."},
                {"answer_text": "When can we close this deal?", "is_correct": False, "explanation": "This is premature before understanding needs."}
            ]
        },

        
        # Automation & AIOps Questions
        {
            "question_text": "What is IBM Maximo Application Suite primarily used for?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Email management", "is_correct": False, "explanation": "Maximo is not for email management."},
                {"answer_text": "Enterprise asset management and maintenance", "is_correct": True, "explanation": "Correct! Maximo helps organizations manage physical assets, maintenance, and operations across their lifecycle."},
                {"answer_text": "Social media marketing", "is_correct": False, "explanation": "Maximo is not a marketing tool."},
                {"answer_text": "Web hosting", "is_correct": False, "explanation": "Maximo is not for web hosting."}
            ]
        },
        {
            "question_text": "A manufacturing company wants to predict when equipment will fail and schedule maintenance proactively. Which Maximo capability helps?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Maximo Manage only", "is_correct": False, "explanation": "While Manage tracks assets, predictive maintenance requires additional capabilities."},
                {"answer_text": "Maximo Health and Predict with AI-powered analytics", "is_correct": True, "explanation": "Correct! Maximo Health and Predict use AI to analyze asset data and predict failures before they occur."},
                {"answer_text": "Manual inspection schedules", "is_correct": False, "explanation": "Predictive maintenance goes beyond manual schedules."},
                {"answer_text": "Maximo is not for maintenance", "is_correct": False, "explanation": "Maintenance is Maximo's core purpose."}
            ]
        },
        {
            "question_text": "What is IBM Instana used for?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Database management", "is_correct": False, "explanation": "Instana is not a database management tool."},
                {"answer_text": "Application performance monitoring (APM) and observability", "is_correct": True, "explanation": "Correct! Instana provides real-time application performance monitoring with automatic discovery and AI-powered insights."},
                {"answer_text": "Email filtering", "is_correct": False, "explanation": "Instana is not for email filtering."},
                {"answer_text": "Data backup", "is_correct": False, "explanation": "Instana is not a backup solution."}
            ]
        },
        {
            "question_text": "What makes Instana different from traditional APM tools?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "It's cheaper", "is_correct": False, "explanation": "Price is not Instana's main differentiator."},
                {"answer_text": "Automatic discovery, 1-second granularity, and AI-powered root cause analysis", "is_correct": True, "explanation": "Correct! Instana automatically discovers all components, provides real-time data, and uses AI to identify issues."},
                {"answer_text": "It only works with IBM applications", "is_correct": False, "explanation": "Instana works with any application and technology stack."},
                {"answer_text": "It requires manual configuration", "is_correct": False, "explanation": "Instana's automatic discovery eliminates manual configuration."}
            ]
        },
        {
            "question_text": "What is IBM Turbonomic used for?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Email automation", "is_correct": False, "explanation": "Turbonomic is not for email automation."},
                {"answer_text": "Application resource management and cloud cost optimization", "is_correct": True, "explanation": "Correct! Turbonomic uses AI to automatically optimize application performance and reduce cloud costs."},
                {"answer_text": "Social media management", "is_correct": False, "explanation": "Turbonomic is not for social media."},
                {"answer_text": "Document management", "is_correct": False, "explanation": "Turbonomic is not for document management."}
            ]
        },
        {
            "question_text": "A customer's cloud costs are spiraling out of control. Which IBM solution can help optimize spending?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Watson Assistant", "is_correct": False, "explanation": "Watson Assistant is for chatbots, not cost optimization."},
                {"answer_text": "Turbonomic for automated resource optimization", "is_correct": True, "explanation": "Correct! Turbonomic continuously analyzes and optimizes resource allocation to reduce costs while maintaining performance."},
                {"answer_text": "QRadar", "is_correct": False, "explanation": "QRadar is for security monitoring."},
                {"answer_text": "Db2", "is_correct": False, "explanation": "Db2 is a database, not a cost optimization tool."}
            ]
        },
        {
            "question_text": "What is IBM Envizi used for?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Network monitoring", "is_correct": False, "explanation": "Envizi is not for network monitoring."},
                {"answer_text": "Environmental, social, and governance (ESG) data management and reporting", "is_correct": True, "explanation": "Correct! Envizi helps organizations track, manage, and report on sustainability metrics and ESG performance."},
                {"answer_text": "Email marketing", "is_correct": False, "explanation": "Envizi is not for email marketing."},
                {"answer_text": "Database optimization", "is_correct": False, "explanation": "Envizi is not for database optimization."}
            ]
        },
        {
            "question_text": "A company needs to track their carbon emissions and sustainability goals. Which IBM solution helps?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Watson Discovery", "is_correct": False, "explanation": "Watson Discovery is for document analysis."},
                {"answer_text": "IBM Envizi", "is_correct": True, "explanation": "Correct! Envizi specializes in tracking environmental data, carbon emissions, and sustainability metrics."},
                {"answer_text": "Maximo", "is_correct": False, "explanation": "While Maximo manages assets, Envizi is specifically for sustainability tracking."},
                {"answer_text": "Cognos Analytics", "is_correct": False, "explanation": "While Cognos can report on data, Envizi is purpose-built for ESG."}
            ]
        },
        {
            "question_text": "What does Maximo Mobile enable?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Social media posting", "is_correct": False, "explanation": "Maximo Mobile is not for social media."},
                {"answer_text": "Field technicians to access work orders and asset data on mobile devices", "is_correct": True, "explanation": "Correct! Maximo Mobile allows technicians to view work orders, update status, and access asset information from smartphones and tablets."},
                {"answer_text": "Video conferencing", "is_correct": False, "explanation": "Maximo Mobile is not for video conferencing."},
                {"answer_text": "Gaming", "is_correct": False, "explanation": "Maximo Mobile is not for gaming."}
            ]
        },
        {
            "question_text": "What is the benefit of using Instana for microservices applications?",
            "category": "Automation & AIOps",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "It makes microservices unnecessary", "is_correct": False, "explanation": "Instana monitors microservices, doesn't replace them."},
                {"answer_text": "Automatic tracing of requests across all microservices with full context", "is_correct": True, "explanation": "Correct! Instana automatically traces requests across complex microservices architectures, showing the complete path and performance."},
                {"answer_text": "It only works with monolithic applications", "is_correct": False, "explanation": "Instana is specifically designed for modern microservices architectures."},
                {"answer_text": "It eliminates the need for monitoring", "is_correct": False, "explanation": "Instana provides monitoring, not eliminates the need for it."}
            ]
        },
        {
            "question_text": "What industries benefit most from Maximo Application Suite?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "Only software companies", "is_correct": False, "explanation": "Maximo serves asset-intensive industries."},
                {"answer_text": "Manufacturing, utilities, transportation, facilities management, and oil & gas", "is_correct": True, "explanation": "Correct! Maximo is ideal for asset-intensive industries that need to manage physical equipment and infrastructure."},
                {"answer_text": "Only retail", "is_correct": False, "explanation": "While retail can use Maximo, it's not the primary industry."},
                {"answer_text": "Only healthcare", "is_correct": False, "explanation": "Healthcare can use Maximo, but it serves many asset-intensive industries."}
            ]
        },
        {
            "question_text": "How does Turbonomic make optimization decisions?",
            "category": "Automation & AIOps",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "Manual rules set by administrators", "is_correct": False, "explanation": "Turbonomic uses AI, not just manual rules."},
                {"answer_text": "AI-driven analysis of application demand and resource supply in real-time", "is_correct": True, "explanation": "Correct! Turbonomic continuously analyzes application needs and available resources, making automated optimization decisions."},
                {"answer_text": "Random selection", "is_correct": False, "explanation": "Turbonomic uses sophisticated AI algorithms."},
                {"answer_text": "It doesn't make decisions", "is_correct": False, "explanation": "Turbonomic's value is in automated decision-making."}
            ]
        },
        {
            "question_text": "What is IBM Verify (formerly Cloud Identity)?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A database verification tool", "is_correct": False, "explanation": "Verify is not for database verification."},
                {"answer_text": "An identity and access management (IAM) solution with SSO and MFA", "is_correct": True, "explanation": "Correct! IBM Verify provides identity management, single sign-on, multi-factor authentication, and access governance."},
                {"answer_text": "A code review tool", "is_correct": False, "explanation": "Verify is not for code review."},
                {"answer_text": "A network testing tool", "is_correct": False, "explanation": "Verify is not for network testing."}
            ]
        },
        {
            "question_text": "What is a key benefit of using Maximo with IoT sensors?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "IoT sensors are not compatible with Maximo", "is_correct": False, "explanation": "Maximo integrates well with IoT."},
                {"answer_text": "Real-time asset monitoring and condition-based maintenance", "is_correct": True, "explanation": "Correct! IoT sensors provide real-time data to Maximo, enabling condition-based maintenance and early problem detection."},
                {"answer_text": "It eliminates the need for maintenance", "is_correct": False, "explanation": "IoT helps optimize maintenance, not eliminate it."},
                {"answer_text": "It only works with IBM sensors", "is_correct": False, "explanation": "Maximo works with sensors from any manufacturer."}
            ]
        },
        {
            "question_text": "What does Instana's automatic discovery feature do?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "Discovers new employees", "is_correct": False, "explanation": "Instana discovers application components, not employees."},
                {"answer_text": "Automatically detects and maps all application components, services, and dependencies", "is_correct": True, "explanation": "Correct! Instana automatically discovers your entire application stack without manual configuration."},
                {"answer_text": "Discovers security vulnerabilities only", "is_correct": False, "explanation": "While it can help identify issues, discovery is about mapping the application."},
                {"answer_text": "It requires manual configuration", "is_correct": False, "explanation": "Automatic discovery eliminates manual configuration."}
            ]
        },
        {
            "question_text": "Why is ESG (Environmental, Social, Governance) reporting important for businesses?",
            "category": "Automation & AIOps",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "It's not important", "is_correct": False, "explanation": "ESG is increasingly important for businesses."},
                {"answer_text": "Regulatory compliance, investor requirements, and corporate responsibility", "is_correct": True, "explanation": "Correct! ESG reporting is required by regulations, demanded by investors, and demonstrates corporate responsibility."},
                {"answer_text": "Only for marketing purposes", "is_correct": False, "explanation": "ESG has real business and regulatory implications."},
                {"answer_text": "Only large companies need it", "is_correct": False, "explanation": "Companies of all sizes are increasingly expected to report on ESG."}
            ]
        },
        {
            "question_text": "What is the ROI of implementing Turbonomic?",
            "category": "Automation & AIOps",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "5% cost savings", "is_correct": False, "explanation": "The ROI is typically much higher."},
                {"answer_text": "30-50% reduction in cloud costs while improving application performance", "is_correct": True, "explanation": "Correct! Organizations typically see 30-50% cost reduction through automated resource optimization."},
                {"answer_text": "No measurable ROI", "is_correct": False, "explanation": "Turbonomic delivers significant measurable ROI."},
                {"answer_text": "Only improves performance, not costs", "is_correct": False, "explanation": "Turbonomic optimizes both performance and costs."}
            ]
        },
        {
            "question_text": "What is Maximo Visual Inspection?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "A tool for creating presentations", "is_correct": False, "explanation": "Maximo Visual Inspection is not for presentations."},
                {"answer_text": "AI-powered computer vision for quality inspection and defect detection", "is_correct": True, "explanation": "Correct! Maximo Visual Inspection uses AI to automatically detect defects and quality issues in manufacturing."},
                {"answer_text": "A video conferencing tool", "is_correct": False, "explanation": "It's not for video conferencing."},
                {"answer_text": "A security camera system", "is_correct": False, "explanation": "While it uses cameras, it's specifically for quality inspection with AI."}
            ]
        },
        {
            "question_text": "How does IBM Verify improve security?",
            "category": "Automation & AIOps",
            "difficulty": "medium",
            "points": 20,
            "answers": [
                {"answer_text": "By eliminating passwords entirely", "is_correct": False, "explanation": "Verify enhances authentication but doesn't eliminate all passwords."},
                {"answer_text": "Multi-factor authentication, risk-based access, and single sign-on", "is_correct": True, "explanation": "Correct! Verify adds multiple layers of security including MFA, adaptive access based on risk, and secure SSO."},
                {"answer_text": "By blocking all access", "is_correct": False, "explanation": "Verify enables secure access, not blocks it."},
                {"answer_text": "It only works for IBM products", "is_correct": False, "explanation": "Verify works with any application."}
            ]
        },
        {
            "question_text": "What is the advantage of Instana's 1-second granularity?",
            "category": "Automation & AIOps",
            "difficulty": "hard",
            "points": 30,
            "answers": [
                {"answer_text": "It's just a marketing claim", "is_correct": False, "explanation": "1-second granularity is a real technical capability."},
                {"answer_text": "Detect and diagnose issues in real-time before users are significantly impacted", "is_correct": True, "explanation": "Correct! 1-second data granularity allows immediate detection of performance issues, enabling faster response."},
                {"answer_text": "It makes monitoring slower", "is_correct": False, "explanation": "Higher granularity provides faster insights, not slower."},
                {"answer_text": "It only works during business hours", "is_correct": False, "explanation": "Instana monitors 24/7 with 1-second granularity."}
            ]
        },
        {
            "question_text": "What is the purpose of a sales demo?",
            "category": "Sales Skills",
            "difficulty": "easy",
            "points": 10,
            "answers": [
                {"answer_text": "To show every feature of the product", "is_correct": False, "explanation": "Showing every feature overwhelms customers."},
                {"answer_text": "To demonstrate how the solution solves the customer's specific problems", "is_correct": True, "explanation": "Correct! Demos should be tailored to show how the solution addresses the customer's needs."},
                {"answer_text": "To impress with technical complexity", "is_correct": False, "explanation": "Complexity can confuse rather than convince."},
                {"answer_text": "To fill time in the meeting", "is_correct": False, "explanation": "Demos should be purposeful, not filler."}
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
