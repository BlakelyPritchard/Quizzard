# Creating Quiz Questions for Quizzard 📝

Multiple approaches to create and manage quiz questions for your IBM product knowledge platform.

---

## 🎯 Option 1: Manual Entry (Recommended for Start)

### Method A: Edit seed_database.py

The simplest way to add questions is to edit the `seed_database.py` file:

```python
questions_data = [
    {
        "question_text": "Your question here?",
        "category": "Watson AI",  # or Cloud, Security, Data & Analytics, Industry
        "difficulty": "easy",     # easy (10pts), medium (20pts), hard (30pts)
        "points": 10,
        "answers": [
            {
                "answer_text": "Wrong answer 1",
                "is_correct": False,
                "explanation": "Why this is wrong"
            },
            {
                "answer_text": "Correct answer",
                "is_correct": True,
                "explanation": "Why this is correct"
            },
            {
                "answer_text": "Wrong answer 2",
                "is_correct": False,
                "explanation": "Why this is wrong"
            },
            {
                "answer_text": "Wrong answer 3",
                "is_correct": False,
                "explanation": "Why this is wrong"
            }
        ]
    },
    # Add more questions...
]
```

**Steps:**
1. Open `backend/seed_database.py`
2. Add your questions to the `questions_data` list
3. Run: `python seed_database.py`

---

## 🤖 Option 2: AI-Generated Questions (Fast & Scalable)

### Using ChatGPT/Claude to Generate Questions

Create a prompt like this:

```
Generate 20 multiple-choice quiz questions about IBM Watson AI products.

Format each question as:
- Question text
- 4 answer options (A, B, C, D)
- Mark the correct answer
- Provide a brief explanation for the correct answer
- Difficulty level (easy/medium/hard)

Topics to cover:
- Watson Assistant
- Watson Discovery
- Watson Natural Language Understanding
- Watson Speech to Text
- Watson Machine Learning
- AutoAI

Make questions practical for sales teams learning about these products.
```

Then convert the AI output to our format.

### Example AI Prompt for Specific Product:

```
I need 10 quiz questions about IBM QRadar for sales training.

Requirements:
- Mix of easy (40%), medium (40%), and hard (20%) questions
- Focus on: what it does, key features, use cases, competitive advantages
- Include common customer questions
- Provide explanations that help sales reps remember the answer

Format as JSON:
{
  "question": "...",
  "difficulty": "easy|medium|hard",
  "answers": [
    {"text": "...", "correct": true/false, "explanation": "..."}
  ]
}
```

---

## 📊 Option 3: Admin API (Build This Next!)

### Create an Admin Panel

Let's add admin endpoints to create questions via API:

```python
# backend/app/api/admin.py

@router.post("/questions", response_model=QuestionResponse)
async def create_question(
    question: QuestionCreate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Create a new question (admin only)"""
    # Create question
    db_question = Question(
        question_text=question.question_text,
        category=question.category,
        difficulty=question.difficulty,
        points=question.points
    )
    db.add(db_question)
    db.flush()
    
    # Create answers
    for answer_data in question.answers:
        db_answer = Answer(
            question_id=db_question.id,
            **answer_data.dict()
        )
        db.add(db_answer)
    
    db.commit()
    db.refresh(db_question)
    return db_question
```

**Benefits:**
- Add questions without restarting server
- Build a web UI for question management
- Team members can contribute questions
- Version control for questions

---

## 📋 Option 4: Import from Spreadsheet

### Create a Google Sheet Template

**Columns:**
- Question Text
- Category
- Difficulty
- Points
- Answer 1
- Answer 1 Correct (TRUE/FALSE)
- Answer 1 Explanation
- Answer 2
- Answer 2 Correct
- Answer 2 Explanation
- Answer 3
- Answer 3 Correct
- Answer 3 Explanation
- Answer 4
- Answer 4 Correct
- Answer 4 Explanation

### Import Script

```python
# backend/import_questions.py
import pandas as pd
from app.core.database import SessionLocal
from app.models.question import Question, Answer

def import_from_csv(filepath):
    df = pd.read_csv(filepath)
    db = SessionLocal()
    
    for _, row in df.iterrows():
        question = Question(
            question_text=row['Question Text'],
            category=row['Category'],
            difficulty=row['Difficulty'],
            points=row['Points']
        )
        db.add(question)
        db.flush()
        
        for i in range(1, 5):
            answer = Answer(
                question_id=question.id,
                answer_text=row[f'Answer {i}'],
                is_correct=row[f'Answer {i} Correct'],
                explanation=row[f'Answer {i} Explanation']
            )
            db.add(answer)
    
    db.commit()
    print(f"Imported {len(df)} questions")

if __name__ == "__main__":
    import_from_csv("questions.csv")
```

**Usage:**
1. Fill out Google Sheet
2. Export as CSV
3. Run: `python import_questions.py`

---

## 🎓 Option 5: Crowdsource from Team

### Team Contribution Process

**Step 1: Create a Question Template**

Share this with your sales team:

```markdown
## New Question Submission

**Your Name:** [Your name]
**Product/Topic:** [e.g., Watson Assistant]

**Question:**
[Write your question here]

**Answers:**
A) [First option]
B) [Second option]
C) [Third option]
D) [Fourth option]

**Correct Answer:** [A/B/C/D]

**Explanation:**
[Why is this the correct answer? What should sales reps remember?]

**Difficulty:** [Easy/Medium/Hard]
**Category:** [Watson AI / Cloud / Security / Data & Analytics / Industry]
```

**Step 2: Review & Add**

Have someone review submissions and add them to the database.

---

## 📚 Question Writing Best Practices

### Good Question Characteristics

✅ **Clear and Specific**
```
Good: "Which Watson service analyzes text for sentiment and emotion?"
Bad: "What does Watson do?"
```

✅ **Practical for Sales**
```
Good: "A customer asks about analyzing customer feedback. Which product would you recommend?"
Bad: "What is the technical architecture of Watson NLU?"
```

✅ **One Clearly Correct Answer**
```
Good: Multiple choice with one definitively correct answer
Bad: "Which is better, Watson Assistant or Discovery?" (subjective)
```

✅ **Helpful Explanations**
```
Good: "Correct! Watson NLU analyzes text for sentiment, emotion, entities, and keywords. Use this when customers need to understand unstructured text data."
Bad: "Correct."
```

### Question Difficulty Guidelines

**Easy (10 points):**
- Basic product identification
- "What is X used for?"
- Simple feature recognition
- Suitable for first week of training

**Medium (20 points):**
- Feature comparisons
- Use case matching
- "Which product for this scenario?"
- Requires understanding of multiple products

**Hard (30 points):**
- Complex scenarios
- Competitive positioning
- Technical details
- Integration questions
- Requires deep product knowledge

---

## 🎯 Recommended Question Distribution

For a balanced quiz platform:

**By Difficulty:**
- 50% Easy questions
- 30% Medium questions
- 20% Hard questions

**By Category:**
- 30% Watson AI (most popular)
- 25% Cloud & Infrastructure
- 20% Security
- 15% Data & Analytics
- 10% Industry Solutions

**Total Questions Needed:**
- **Minimum:** 50 questions (for variety)
- **Good:** 100-200 questions
- **Excellent:** 300+ questions

---

## 🚀 Quick Start: Add 10 Questions Now

### 1. Pick a Product
Choose one IBM product you know well (e.g., Watson Assistant)

### 2. Create Questions
- 5 easy questions (what it does, key features)
- 3 medium questions (use cases, comparisons)
- 2 hard questions (technical details, competitive advantages)

### 3. Use This Template

```python
{
    "question_text": "What is the primary purpose of Watson Assistant?",
    "category": "Watson AI",
    "difficulty": "easy",
    "points": 10,
    "answers": [
        {
            "answer_text": "Data storage and backup",
            "is_correct": False,
            "explanation": "Watson Assistant is not for data storage."
        },
        {
            "answer_text": "Building conversational AI and chatbots",
            "is_correct": True,
            "explanation": "Correct! Watson Assistant helps build AI-powered chatbots and virtual assistants for customer service and support."
        },
        {
            "answer_text": "Network security monitoring",
            "is_correct": False,
            "explanation": "Security monitoring is handled by IBM Security products."
        },
        {
            "answer_text": "Email marketing automation",
            "is_correct": False,
            "explanation": "Watson Assistant is not for email marketing."
        }
    ]
}
```

### 4. Add to seed_database.py

Copy your questions into the `questions_data` list in `seed_database.py`

### 5. Run the Seed Script

```bash
cd backend
python seed_database.py
```

---

## 🔄 Ongoing Question Management

### Weekly Process

**Monday:**
- Review quiz analytics
- Identify questions with low accuracy (too hard or unclear)
- Plan new questions for underrepresented categories

**Wednesday:**
- Add 5-10 new questions
- Update any outdated product information
- Review team submissions

**Friday:**
- Test new questions
- Update seed script
- Deploy to production

### Quality Metrics to Track

- **Question Accuracy Rate:** % of users who answer correctly
- **Time to Answer:** Average time spent per question
- **Skip Rate:** How often questions are skipped
- **Category Balance:** Ensure even distribution

---

## 💡 Pro Tips

### 1. Start Small, Grow Gradually
- Week 1: 20 questions (4 per category)
- Week 2: 40 questions
- Week 3: 60 questions
- Month 2: 100+ questions

### 2. Use Real Customer Questions
Ask your sales team: "What do customers always ask about?"
Turn those into quiz questions.

### 3. Update Regularly
- New product launches → new questions
- Product updates → update existing questions
- Competitive changes → update positioning questions

### 4. Make It Fun
- Add personality to explanations
- Use real-world scenarios
- Include "did you know?" facts
- Reference actual customer wins

### 5. Test Your Questions
Before adding, ask yourself:
- Is there ONE clearly correct answer?
- Would this help a sales rep in a real conversation?
- Is the explanation helpful and memorable?
- Is the difficulty level appropriate?

---

## 📞 Need Help?

### Resources for Question Ideas

**IBM Documentation:**
- Product pages on ibm.com
- Solution briefs
- Customer case studies
- Competitive battle cards

**Internal Resources:**
- Sales enablement materials
- Product training decks
- Demo scripts
- Win/loss analysis

**Ask Your Team:**
- What do customers ask most?
- What do new hires struggle with?
- What differentiates us from competitors?
- What closes deals?

---

## 🎯 Next Steps

1. **This Week:** Add 20 questions using the manual method
2. **Next Week:** Set up admin API for easier question management
3. **Month 2:** Build web UI for question management
4. **Month 3:** Implement AI-assisted question generation

---

**Remember:** Quality > Quantity. Start with 20 great questions rather than 100 mediocre ones!

Good luck! 🚀