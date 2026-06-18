import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { userAPI } from '../utils/api';

const CATEGORIES = [
  { name: 'Watson AI', icon: '🤖', color: 'bg-blue-500' },
  { name: 'Data & Analytics', icon: '📊', color: 'bg-indigo-500' },
  { name: 'Cloud & Infrastructure', icon: '☁️', color: 'bg-cyan-500' },
  { name: 'Security', icon: '🔒', color: 'bg-red-500' },
  { name: 'Sales Skills', icon: '💼', color: 'bg-green-500' },
  { name: 'Automation & AIOps', icon: '⚙️', color: 'bg-purple-500' },
  { name: 'Industry Solutions', icon: '🏭', color: 'bg-yellow-500' },
];

const DIFFICULTY_LEVELS = [
  { value: 'easy', label: 'Easy', color: 'bg-green-100 text-green-800' },
  { value: 'medium', label: 'Medium', color: 'bg-yellow-100 text-yellow-800' },
  { value: 'hard', label: 'Hard', color: 'bg-red-100 text-red-800' },
];

const Dashboard = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [stats, setStats] = useState(null);
  const [selectedCategories, setSelectedCategories] = useState([]);
  const [selectedDifficulty, setSelectedDifficulty] = useState('');
  const [numQuestions, setNumQuestions] = useState(5);

  useEffect(() => {
    loadStats();
    
    // Reload stats when user returns to dashboard (e.g., after completing a quiz)
    const handleFocus = () => {
      loadStats();
    };
    
    window.addEventListener('focus', handleFocus);
    return () => window.removeEventListener('focus', handleFocus);
  }, []);

  const loadStats = async () => {
    try {
      const response = await userAPI.getStats();
      setStats(response.data);
    } catch (error) {
      console.error('Failed to load stats:', error);
    }
  };

  const toggleCategory = (categoryName) => {
    setSelectedCategories(prev => 
      prev.includes(categoryName)
        ? prev.filter(c => c !== categoryName)
        : [...prev, categoryName]
    );
  };

  const startQuiz = () => {
    if (selectedCategories.length === 0) {
      alert('Please select at least one category');
      return;
    }

    const quizConfig = {
      category: selectedCategories[0], // Backend expects single category
      difficulty: selectedDifficulty || undefined,
      num_questions: numQuestions,
    };

    navigate('/quiz', { state: quizConfig });
  };

  const startDailyQuiz = () => {
    navigate('/quiz', { state: { daily: true } });
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <div className="flex items-center space-x-4">
              <h1 className="text-2xl font-bold text-primary-600">🧙‍♂️ Quizzard</h1>
              <span className="text-gray-600">Welcome, {user?.name}!</span>
            </div>
            <div className="flex items-center space-x-4">
              <button
                onClick={() => navigate('/leaderboard')}
                className="text-gray-600 hover:text-primary-600 font-medium"
              >
                🏆 Leaderboard
              </button>
              <button
                onClick={() => navigate('/profile')}
                className="text-gray-600 hover:text-primary-600 font-medium"
              >
                👤 Profile
              </button>
              <button
                onClick={logout}
                className="text-gray-600 hover:text-red-600 font-medium"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Cards */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
            <div className="card">
              <div className="text-sm text-gray-600 mb-1">Total Points</div>
              <div className="text-3xl font-bold text-primary-600">{stats.total_points}</div>
            </div>
            <div className="card">
              <div className="text-sm text-gray-600 mb-1">Current Streak</div>
              <div className="text-3xl font-bold text-orange-600">{stats.current_streak} 🔥</div>
            </div>
            <div className="card">
              <div className="text-sm text-gray-600 mb-1">Longest Streak</div>
              <div className="text-3xl font-bold text-green-600">{stats.longest_streak}</div>
            </div>
            <div className="card">
              <div className="text-sm text-gray-600 mb-1">Badges Earned</div>
              <div className="text-3xl font-bold text-purple-600">{stats.badges_count}</div>
            </div>
          </div>
        )}

        {/* Daily Quiz */}
        <div className="card mb-8 bg-gradient-to-r from-primary-500 to-primary-600 text-white">
          <div className="flex justify-between items-center">
            <div>
              <h2 className="text-2xl font-bold mb-2">📅 Daily Quiz</h2>
              <p className="text-primary-100">Take today's quiz and maintain your streak!</p>
            </div>
            <button
              onClick={startDailyQuiz}
              className="bg-white text-primary-600 hover:bg-primary-50 font-semibold py-3 px-6 rounded-lg transition-colors"
            >
              Start Daily Quiz
            </button>
          </div>
        </div>

        {/* Custom Quiz Builder */}
        <div className="card">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">🎯 Create Custom Quiz</h2>

          {/* Category Selection */}
          <div className="mb-6">
            <h3 className="text-lg font-semibold text-gray-700 mb-3">Select Categories</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {CATEGORIES.map((category) => (
                <button
                  key={category.name}
                  onClick={() => toggleCategory(category.name)}
                  className={`p-4 rounded-lg border-2 transition-all ${
                    selectedCategories.includes(category.name)
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                >
                  <div className="flex items-center space-x-3">
                    <span className="text-3xl">{category.icon}</span>
                    <span className="font-medium text-gray-800">{category.name}</span>
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Difficulty Selection */}
          <div className="mb-6">
            <h3 className="text-lg font-semibold text-gray-700 mb-3">Difficulty (Optional)</h3>
            <div className="flex space-x-4">
              <button
                onClick={() => setSelectedDifficulty('')}
                className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                  selectedDifficulty === ''
                    ? 'bg-gray-800 text-white'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                All Levels
              </button>
              {DIFFICULTY_LEVELS.map((level) => (
                <button
                  key={level.value}
                  onClick={() => setSelectedDifficulty(level.value)}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    selectedDifficulty === level.value
                      ? level.color
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  {level.label}
                </button>
              ))}
            </div>
          </div>

          {/* Number of Questions */}
          <div className="mb-6">
            <h3 className="text-lg font-semibold text-gray-700 mb-3">Number of Questions</h3>
            <div className="flex items-center space-x-4">
              <input
                type="range"
                min="3"
                max="10"
                value={numQuestions}
                onChange={(e) => setNumQuestions(parseInt(e.target.value))}
                className="flex-1"
              />
              <span className="text-2xl font-bold text-primary-600 w-12 text-center">
                {numQuestions}
              </span>
            </div>
          </div>

          {/* Start Button */}
          <button
            onClick={startQuiz}
            disabled={selectedCategories.length === 0}
            className="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed text-lg py-3"
          >
            Start Custom Quiz
          </button>
        </div>
      </main>
    </div>
  );
};

export default Dashboard;

// Made with Bob
