# Quizzard Setup Guide 🚀

Complete setup instructions for the Quizzard Quiz Platform.

## Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Node.js 18+ (for frontend, coming soon)
- Git

## Step 1: Install PostgreSQL

### macOS (using Homebrew):
```bash
brew install postgresql@15
brew services start postgresql@15

# Create database
createdb quizzard

# Or using psql:
psql postgres
CREATE DATABASE quizzard;
\q
```

### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo -u postgres createdb quizzard
```

### Windows:
Download and install from https://www.postgresql.org/download/windows/

## Step 2: Clone and Setup Backend

```bash
# Navigate to project
cd ~/Desktop/Quizzard/backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Configure Environment

The `.env` file is already created. Update if needed:

```bash
# Edit .env file
nano .env

# Update DATABASE_URL if your PostgreSQL credentials are different:
DATABASE_URL=postgresql://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/quizzard
```

## Step 4: Seed the Database

```bash
# Make sure virtual environment is activated
python seed_database.py
```

You should see:
```
🌱 Seeding database...

✅ Created 6 badges
✅ Created 12 questions with answers

✅ Database seeded successfully!
```

## Step 5: Start the API

```bash
# Start the development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 6: Test the API

### Option 1: Interactive API Docs
Open your browser and visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Option 2: Using curl

**1. Register a user:**
```bash
curl -X POST "http://localhost:8000/api/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@ibm.com",
    "name": "Test User",
    "team": "Sales",
    "password": "password123"
  }'
```

**2. Login:**
```bash
curl -X POST "http://localhost:8000/api/users/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@ibm.com&password=password123"
```

Save the `access_token` from the response.

**3. Get daily quiz:**
```bash
curl -X POST "http://localhost:8000/api/quiz/daily" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**4. Submit quiz:**
```bash
curl -X POST "http://localhost:8000/api/quiz/submit" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "quiz_id": "QUIZ_ID_FROM_PREVIOUS_RESPONSE",
    "answers": [
      {"question_id": 1, "answer_id": 2, "time_taken_seconds": 10},
      {"question_id": 2, "answer_id": 6, "time_taken_seconds": 15}
    ]
  }'
```

**5. Check leaderboard:**
```bash
curl "http://localhost:8000/api/leaderboard/global"
```

## API Endpoints

### Authentication
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - Login and get token
- `GET /api/users/me` - Get current user info
- `GET /api/users/me/stats` - Get user statistics

### Quiz
- `POST /api/quiz/daily` - Get daily quiz (5 questions)
- `POST /api/quiz/random` - Get random quiz with filters
- `POST /api/quiz/submit` - Submit quiz answers
- `GET /api/quiz/categories` - List all categories
- `GET /api/quiz/stats` - Get user quiz statistics

### Leaderboard
- `GET /api/leaderboard/global` - Global rankings
- `GET /api/leaderboard/weekly` - This week's top performers
- `GET /api/leaderboard/team/{team}` - Team rankings
- `GET /api/leaderboard/streaks` - Streak leaderboard

## Troubleshooting

### Database Connection Error
```
sqlalchemy.exc.OperationalError: could not connect to server
```

**Solution:**
- Check PostgreSQL is running: `pg_isready`
- Verify database exists: `psql -l | grep quizzard`
- Check DATABASE_URL in .env file

### Import Errors
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution:**
- Activate virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Port Already in Use
```
ERROR: [Errno 48] Address already in use
```

**Solution:**
```bash
# Find process using port 8000
lsof -ti:8000

# Kill the process
kill -9 $(lsof -ti:8000)
```

### Database Schema Issues
```
sqlalchemy.exc.ProgrammingError: relation does not exist
```

**Solution:**
- Drop and recreate database:
```bash
dropdb quizzard
createdb quizzard
python seed_database.py
```

## Development Workflow

### Making Changes

1. **Activate virtual environment:**
```bash
source venv/bin/activate
```

2. **Make your changes to the code**

3. **The server will auto-reload** (if using `--reload` flag)

4. **Test your changes** at http://localhost:8000/docs

### Adding New Questions

Edit `seed_database.py` and add to `questions_data` list, then:
```bash
python seed_database.py
```

### Database Migrations (Future)

When you modify models, create migrations:
```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Next Steps

- [ ] Build React frontend
- [ ] Implement Microsoft Teams bot
- [ ] Add more quiz questions
- [ ] Deploy to production
- [ ] Set up CI/CD pipeline

## Useful Commands

```bash
# Start API
uvicorn app.main:app --reload

# Run tests (when added)
pytest

# Check code style
black app/
flake8 app/

# Database shell
psql quizzard

# View logs
tail -f logs/app.log
```

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## Support

If you encounter issues:
1. Check this guide
2. Review error messages carefully
3. Check the GitHub Issues
4. Ask your team lead

---

**Happy Coding! 🎯**