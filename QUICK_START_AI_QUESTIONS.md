
# 🚀 Quick Start: Generate Your First 10 Questions in 5 Minutes

This is your step-by-step guide to generate quiz questions using AI **right now**.

---

## ⚡ 5-Minute Workflow

### Step 1: Open ChatGPT or Claude (1 minute)

Go to one of these:
- **ChatGPT**: https://chat.openai.com (recommended - free tier works!)
- **Claude**: https://claude.ai
- **Gemini**: https://gemini.google.com

### Step 2: Copy This Exact Prompt (30 seconds)

```
I need you to generate quiz questions for IBM sales training. These questions will help new sales interns learn about IBM products.

REQUIREMENTS:
- Generate 10 multiple-choice questions
- Each question has 4 answer options (A, B, C, D)
- Exactly ONE correct answer per question
- Include a brief explanation for the correct answer
- Mix difficulty levels: 5 easy, 3 medium, 2 hard
- Focus on practical sales knowledge, not deep technical details

TOPIC: Watson Assistant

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

### Step 3: Get AI Response (1 minute)

The AI will generate 10 questions in the format above. Review them quickly.

### Step 4: Convert to Python Format (2 minutes)

Now ask the AI to convert to Python:

```
Perfect! Now convert all 10 questions to this Python dictionary format that I can copy-paste directly into my code:

[
    {
        "question_text": "What is Watson Assistant primarily used for?",
        "category": "Watson AI",
        "difficulty": "easy",
        "points": 10,
        "answers": [
            {
                "answer_text": "Image recognition and classification",
                "is_correct": False,
                "explanation": "Watson Assistant is not designed for image recognition."
            },
            {
                "answer_text": "Building conversational AI chatbots and virtual assistants",
                "is_correct": True,
                "explanation": "Correct! Watson Assistant is IBM's platform for building AI-powered chatbots and virtual assistants."
            },
            {
                "answer_text": "Data backup and recovery",
                "is_correct": False,
                "explanation": "Data backup is not the purpose of Watson Assistant."
            },
            {
                "answer_text": "Network security monitoring",
                "is_correct": False,
                "explanation": "Network security is handled by IBM Security products like QRadar."
            }
        ]
    }
]

Output as a complete Python list with all 10 questions.
```

### Step 5: Add to Your Database (1 minute)

1. Copy the Python output from AI
2. Open `backend/seed_database.py`
3. Find the `questions_data = [...]` section
4. Paste your new questions at the end of the list (before the closing `]`)
5. Save the file

### Step 6: Run the Seed Script (30 seconds)

```bash
cd /Users/blakelypritchard/Desktop/Quizzard/backend
python seed_database.py
```

**Done! You just added 10 questions to your quiz platform!** 🎉

---

## 📋 What to Generate Next

### Recommended Order (100 questions total)

**Week 1: Watson AI Products (40 questions)**
- [ ] Watson Assistant (10 questions) ← Start here!
- [ ] Watson Discovery (10 questions)
- [ ] Watson Natural Language Understanding (10 questions)
- [ ] Watson Speech Services (10 questions)

**Week 2: Cloud & Infrastructure (30 questions)**
- [ ] Red Hat OpenShift (10 questions)
- [ ] IBM Cloud Pak for Data (10 questions)
- [ ] IBM Cloud Services (10 questions)

**Week 3: Security & Data (30 questions)**
- [ ] QRadar SIEM (10 questions)
- [ ] Guardium Data Security (10 questions)
- [ ] Db2 & Cognos Analytics (10 questions)

---

## 🎯 Example: Complete First Session

Let's generate Watson Assistant questions right now!

### 1. Use the Master Prompt

Copy the prompt from Step 2 above and paste into ChatGPT.

