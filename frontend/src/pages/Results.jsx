import { useNavigate, useLocation } from 'react-router-dom';

const Results = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { score, totalQuestions, totalPoints } = location.state || {};

  if (!score && score !== 0) {
    navigate('/dashboard');
    return null;
  }

  const percentage = Math.round((score / totalPoints) * 100);
  
  const getPerformanceMessage = () => {
    if (percentage >= 90) return { emoji: '🏆', message: 'Outstanding!', color: 'text-yellow-600' };
    if (percentage >= 75) return { emoji: '🌟', message: 'Great Job!', color: 'text-green-600' };
    if (percentage >= 60) return { emoji: '👍', message: 'Good Work!', color: 'text-blue-600' };
    if (percentage >= 40) return { emoji: '📚', message: 'Keep Learning!', color: 'text-orange-600' };
    return { emoji: '💪', message: 'Keep Trying!', color: 'text-red-600' };
  };

  const performance = getPerformanceMessage();

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-500 to-primary-700 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-2xl p-8 w-full max-w-2xl">
        <div className="text-center">
          {/* Emoji */}
          <div className="text-8xl mb-4">{performance.emoji}</div>
          
          {/* Performance Message */}
          <h1 className={`text-4xl font-bold mb-2 ${performance.color}`}>
            {performance.message}
          </h1>
          
          {/* Score */}
          <div className="my-8">
            <div className="text-6xl font-bold text-primary-600 mb-2">
              {score} / {totalPoints}
            </div>
            <div className="text-2xl text-gray-600">
              {percentage}% Correct
            </div>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 gap-4 mb-8">
            <div className="bg-gray-50 rounded-lg p-4">
              <div className="text-sm text-gray-600 mb-1">Questions</div>
              <div className="text-2xl font-bold text-gray-800">{totalQuestions}</div>
            </div>
            <div className="bg-gray-50 rounded-lg p-4">
              <div className="text-sm text-gray-600 mb-1">Points Earned</div>
              <div className="text-2xl font-bold text-primary-600">{score}</div>
            </div>
          </div>

          {/* Actions */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <button
              onClick={() => navigate('/dashboard')}
              className="btn-primary"
            >
              Back to Dashboard
            </button>
            <button
              onClick={() => navigate('/leaderboard')}
              className="btn-secondary"
            >
              View Leaderboard
            </button>
          </div>

          {/* Motivational Message */}
          <div className="mt-8 p-4 bg-primary-50 rounded-lg">
            <p className="text-primary-800">
              {percentage >= 75 
                ? "You're mastering IBM products! Keep up the excellent work! 🚀"
                : "Every quiz makes you stronger. Review the topics and try again! 💪"}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Results;

// Made with Bob
