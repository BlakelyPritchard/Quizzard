# AI Question Generator Guide 🤖

Complete guide to using AI (ChatGPT, Claude, or other LLMs) to generate quiz questions quickly and at scale.

---

## 🎯 Quick Start: Generate 50 Questions in 10 Minutes

### Step 1: Choose Your AI Tool

**Recommended Options:**
- **ChatGPT** (GPT-4 or GPT-3.5) - https://chat.openai.com
- **Claude** (Anthropic) - https://claude.ai
- **IBM watsonx.ai** - Use IBM's own AI! (if you have access)
- **Gemini** (Google) - https://gemini.google.com

### Step 2: Use This Master Prompt

Copy and paste this into your AI tool:

```
I need you to generate quiz questions for IBM sales training. These questions will help new sales interns learn about IBM products.

REQUIREMENTS:
- Generate 10 multiple-choice questions
- Each question has 4 answer options (A, B, C, D)
- Exactly ONE correct answer per question
- Include a brief explanation for the correct answer
- Mix difficulty levels: 5 easy, 3 medium, 2 hard
- Focus on practical sales knowledge, not deep technical details

TOPIC: [INSERT TOPIC HERE - e.g., "Watson Assistant"]

FORMAT YOUR RESPONSE EXACTLY LIKE THIS:

---
QUESTION 1
Difficulty: easy
Question: What is Watson Assistant primarily used for?

A) Image recognition and classification
B) Building conversational AI chatbots and virtual assistants
C) Data backup and recovery
D) Network security monitoring

Correct Answer: B
Explanation: Watson Assistant is IBM's platform for building AI-powered chatbots and virtual assistants. It helps businesses automate customer service and support through natural language conversations.
---

Continue this format for all 10 questions.

TOPICS TO COVER:
- What the product does (main purpose)
- Key features and capabilities
- Common use cases
- When to recommend it to customers
- How it compares to alternatives
- Pricing/deployment options (if relevant)

Make questions practical for sales conversations. Focus on "What would a sales rep need to know to sell this?"
```

### Step 3: Generate Questions for Each Product

Run the prompt multiple times with different topics:

**Watson AI Products:**
1. Watson Assistant (10 questions)
2. Watson Discovery (10 questions)
3. Watson Natural Language Understanding (10 questions)
4. Watson Speech to Text (5 questions)
5. AutoAI (5 questions)

**Cloud & Infrastructure:**
1. Red Hat OpenShift (10 questions)
2. IBM Cloud Pak for Data (10 questions)
3. IBM Cloud Services (10 questions)

**Security:**
1. QRadar (10 questions)
2. Guardium (10 questions)
3. IBM Security Services (5 questions)

**Data & Analytics:**
1. Db2 (10 questions)
2. Cognos Analytics (10 questions)
3. DataStage (5 questions)

**Total: 120 questions in about 30 minutes!**

---

## 📝 Converting AI Output to Python Format

### Option A: Manual Conversion (Recommended for Learning)

Take the AI output and convert it to Python format:

**AI Output:**
```
QUESTION 1
Difficulty: easy
Question: What is Watson Assistant primarily used for?

A) Image recognition
B) Building conversational AI chatbots
C) Data backup
D) Network security

Correct Answer: B
Explanation: Watson Assistant is IBM's platform for building AI-powered chatbots...
```

**Convert to Python:**
```python
{
    "question_text": "What is Watson Assistant primarily used for?",
    "category": "Watson AI",
    "difficulty": "easy",
    "points": 10,
    "answers": [
        {
            "answer_text": "Image recognition",
            "is_correct": False,
            "explanation": "Watson Assistant is not for image recognition."
        },
        {
            "answer_text": "Building conversational AI chatbots",
            "is_correct": True,
            "explanation": "Correct! Watson Assistant is IBM's platform for building AI-powered chatbots and virtual assistants."
        },
        {
            "answer_text": "Data backup",
            "is_correct": False,
            "explanation": "Data backup is not the purpose of Watson Assistant."
        },
        {
            "answer_text": "Network security",
            "is_correct": False,
            "explanation": "Network security is handled by IBM Security products."
        }
    ]
}
```

### Option B: Use AI to Convert Format

Ask the AI to output in Python format directly:

```
Now convert all 10 questions to this Python dictionary format:

{
    "question_text": "...",
    "category": "Watson AI",
    "difficulty": "easy",
    "points": 10,
    "answers": [
        {"answer_text": "...", "is_correct": False, "explanation": "..."},
        {"answer_text": "...", "is_correct": True, "explanation": "..."},
        {"answer_text": "...", "is_correct": False, "explanation": "..."},
        {"answer_text": "...", "is_correct": False, "explanation": "..."}
    ]
}

Output as a Python list that I can copy-paste directly into my code.
```

---

## 🎨 Advanced Prompts for Better Questions

### Prompt for Use Case Questions

```
Generate 10 quiz questions about Watson Assistant that focus on WHEN to recommend it.

Format: "A customer says [scenario]. Which IBM product would you recommend?"

Example:
Question: A retail company wants to automate their customer service chat on their website. Which product should you recommend?
A) Watson Discovery
B) Watson Assistant ✓
C) QRadar
D) Cognos Analytics

Make questions realistic based on actual customer scenarios.
```

### Prompt for Competitive Questions

```
Generate 10 quiz questions about how IBM Watson compares to competitors.

Focus on:
- Key differentiators
- When IBM is the better choice
- Unique IBM capabilities
- Pricing/deployment advantages

Example:
Question: What is a key advantage of Watson Assistant over basic chatbot builders?
A) It's free
B) It uses advanced NLP and can understand context ✓
C) It only works in English
D) It requires no training

Make questions help sales reps handle competitive objections.
```

### Prompt for Feature-Specific Questions

```
Generate 10 quiz questions specifically about Watson Assistant's key features:
- Intent recognition
- Entity extraction
- Dialog management
- Integration capabilities
- Multi-language support
- Analytics and insights

Make questions practical: "A customer asks about [feature]. What do you tell them?"
```

---

## 🔄 Batch Generation Workflow

### Day 1: Watson AI (30 questions)
1. Open ChatGPT/Claude
2. Use master prompt for Watson Assistant (10 questions)
3. Use master prompt for Watson Discovery (10 questions)
4. Use master prompt for Watson NLU (10 questions)
5. Convert to Python format
6. Add to `seed_database.py`
7. Run seed script

### Day 2: Cloud & Security (30 questions)
1. OpenShift (10 questions)
2. Cloud Pak for Data (10 questions)
3. QRadar (10 questions)

### Day 3: Data & Industry (30 questions)
1. Db2 (10 questions)
2. Cognos Analytics (10 questions)
3. Industry Solutions (10 questions)

**Result: 90 questions in 3 days!**

---

## ✅ Quality Control Checklist

After AI generates questions, review each one:

- [ ] Question is clear and unambiguous
- [ ] Exactly ONE correct answer
- [ ] Wrong answers are plausible (not obviously wrong)
- [ ] Explanation is helpful and memorable
- [ ] Difficulty level is appropriate
- [ ] Relevant to sales conversations
- [ ] Factually accurate (verify with IBM docs)
- [ ] No typos or grammar errors

---

## 🎯 Example: Complete Workflow

### 1. Generate Questions

**Prompt to ChatGPT:**
```
Generate 10 quiz questions about IBM QRadar for sales training.
Mix: 5 easy, 3 medium, 2 hard.
Focus on what sales reps need to know to sell QRadar.
```

### 2. Review AI Output

Check for accuracy, clarity, and relevance.

### 3. Convert to Python

```python
watson_questions = [
    {
        "question_text": "What is IBM QRadar primarily used for?",
        "category": "Security",
        "difficulty": "easy",
        "points": 10,
        "answers": [
            {
                "answer_text": "Email marketing",
                "is_correct": False,
                "explanation": "QRadar is not for email marketing."
            },
            {
                "answer_text": "Security information and event management (SIEM)",
                "is_correct": True,
                "explanation": "Correct! QRadar is IBM's SIEM platform for threat detection and security monitoring."
            },
            {
                "answer_text": "Database management",
                "is_correct": False,
                "explanation": "Database management is handled by Db2."
            },
            {
                "answer_text": "Cloud storage",
                "is_correct": False,
                "explanation": "QRadar is not a storage solution."
            }
        ]
    },
    # ... 9 more questions
]
```

### 4. Add to seed_database.py

Open `backend/seed_database.py` and add your questions to the `questions_data` list.

### 5. Run Seed Script

```bash
cd backend
python seed_database.py
```

### 6. Test

```bash
uvicorn app.main:app --reload
# Visit http://localhost:8000/docs
# Try the /api/quiz/daily endpoint
```

---

## 🚀 Pro Tips

### 1. Use Follow-up Prompts

After initial generation:
```
"Make question 3 easier - it's too technical"
"Add more context to the explanation for question 7"
"Generate 5 more questions about Watson Assistant pricing"
```

### 2. Generate in Batches

Don't try to generate all 100 questions at once. Do 10-20 at a time for better quality.

### 3. Mix Question Types

- 40% "What is X?" (identification)
- 30% "When to use X?" (use cases)
- 20% "How does X compare?" (competitive)
- 10% "What feature does X?" (features)

### 4. Verify with IBM Docs

Always double-check facts against official IBM documentation:
- ibm.com product pages
- IBM documentation
- Solution briefs
- Competitive battle cards

### 5. Test Questions with Team

Before adding 100 questions, test 10 with your team:
- Are they too easy/hard?
- Are explanations helpful?
- Do they cover the right topics?

---

## 📊 Tracking Your Progress

Create a simple spreadsheet:

| Product | Questions Generated | Questions Added | Status |
|---------|-------------------|-----------------|--------|
| Watson Assistant | 10 | 10 | ✅ Done |
| Watson Discovery | 10 | 10 | ✅ Done |
| Watson NLU | 10 | 5 | 🔄 In Progress |
| OpenShift | 0 | 0 | ⏳ To Do |

---

## 🎓 Sample Prompts Library

### For New Products
```
I need 10 quiz questions about [PRODUCT NAME] for IBM sales training.

Product info:
- Purpose: [what it does]
- Key features: [list 3-5 features]
- Target customers: [who buys it]
- Competitors: [main alternatives]

Generate questions that help sales reps:
1. Explain what it does
2. Know when to recommend it
3. Understand key differentiators
4. Handle common objections

Mix: 5 easy, 3 medium, 2 hard questions.
```

### For Industry-Specific
```
Generate 10 quiz questions about IBM solutions for the [INDUSTRY] industry.

Focus on:
- Industry-specific challenges
- How IBM solutions address them
- Success stories/use cases
- Competitive advantages in this industry

Make questions practical for sales conversations with [INDUSTRY] customers.
```

### For Competitive Positioning
```
Generate 10 quiz questions comparing IBM [PRODUCT] to [COMPETITOR].

Focus on:
- Key differentiators
- When IBM is the better choice
- Unique IBM capabilities
- How to handle "Why not [COMPETITOR]?" objections

Help sales reps confidently position IBM against competition.
```

---

## 🎯 Next Steps

1. **Today:** Generate 20 questions using AI (2 products × 10 questions)
2. **This Week:** Reach 50 total questions
3. **This Month:** Reach 100+ questions
4. **Ongoing:** Add 10-20 new questions weekly

---

## 💡 Bonus: Using IBM watsonx.ai

If you have access to IBM watsonx.ai, use it to generate questions! This showcases IBM's own AI capabilities.

**Prompt for watsonx.ai:**
```
Generate 10 multiple-choice quiz questions about IBM Watson products for sales training. Each question should have 4 options with one correct answer and an explanation. Focus on practical sales knowledge.
```

This is a great demo of IBM AI helping train IBM sales teams! 🎯

---

**Ready to generate questions? Start with the master prompt above and create your first 10 questions!** 🚀