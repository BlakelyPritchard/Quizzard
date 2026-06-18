import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { leaderboardAPI } from '../utils/api';
import { useAuth } from '../hooks/useAuth';

const Leaderboard = () => {
  const navigate = useNavigate();
  const { user } = useAuth();
  const [leaderboard, setLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);
  const [view, setView] = useState('global'); // 'global' or 'team'

  useEffect(() => {
    loadLeaderboard();
  }, [view]);

  const loadLeaderboard = async () => {
    try {
      setLoading(true);
      let response;
      
      if (view === 'global') {
        response = await leaderboardAPI.getGlobal();
      } else {
        response = await leaderboardAPI.getTeam(user.team);
      }
      
      setLeaderboard(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Failed to load leaderboard:', error);
      setLoading(false);
    }
  };

  const getRankEmoji = (rank) => {
    if (rank === 1) return '🥇';
    if (rank === 2) return '🥈';
    if (rank === 3) return '🥉';
    return `#${rank}`;
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <h1 className="text-2xl font-bold text-primary-600">🏆 Leaderboard</h1>
            <button
              onClick={() => navigate('/dashboard')}
              className="text-gray-600 hover:text-primary-600 font-medium"
            >
              ← Back to Dashboard
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* View Toggle */}
        <div className="flex justify-center mb-8">
          <div className="inline-flex rounded-lg border border-gray-200 bg-white p-1">
            <button
              onClick={() => setView('global')}
              className={`px-6 py-2 rounded-md font-medium transition-colors ${
                view === 'global'
                  ? 'bg-primary-600 text-white'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              🌍 Global
            </button>
            {user?.team && (
              <button
                onClick={() => setView('team')}
                className={`px-6 py-2 rounded-md font-medium transition-colors ${
                  view === 'team'
                    ? 'bg-primary-600 text-white'
                    : 'text-gray-600 hover:text-gray-800'
                }`}
              >
                👥 My Team
              </button>
            )}
          </div>
        </div>

        {/* Leaderboard */}
        <div className="card">
          {loading ? (
            <div className="text-center py-12">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
              <p className="text-gray-600">Loading leaderboard...</p>
            </div>
          ) : leaderboard.length === 0 ? (
            <div className="text-center py-12">
              <div className="text-6xl mb-4">📊</div>
              <p className="text-gray-600">No data available yet</p>
            </div>
          ) : (
            <div className="space-y-2">
              {leaderboard.map((entry, index) => {
                const isCurrentUser = entry.user_id === user?.id;
                const rank = index + 1;
                
                return (
                  <div
                    key={entry.user_id}
                    className={`flex items-center justify-between p-4 rounded-lg transition-colors ${
                      isCurrentUser
                        ? 'bg-primary-50 border-2 border-primary-500'
                        : 'bg-gray-50 hover:bg-gray-100'
                    }`}
                  >
                    <div className="flex items-center space-x-4 flex-1">
                      {/* Rank */}
                      <div className="w-12 text-center">
                        <span className="text-2xl font-bold">
                          {getRankEmoji(rank)}
                        </span>
                      </div>

                      {/* User Info */}
                      <div className="flex-1">
                        <div className="font-semibold text-gray-800">
                          {entry.name}
                          {isCurrentUser && (
                            <span className="ml-2 text-sm text-primary-600">(You)</span>
                          )}
                        </div>
                        {entry.team && (
                          <div className="text-sm text-gray-600">{entry.team}</div>
                        )}
                      </div>

                      {/* Stats */}
                      <div className="flex items-center space-x-6">
                        <div className="text-center">
                          <div className="text-sm text-gray-600">Points</div>
                          <div className="text-xl font-bold text-primary-600">
                            {entry.total_points}
                          </div>
                        </div>
                        <div className="text-center">
                          <div className="text-sm text-gray-600">Streak</div>
                          <div className="text-xl font-bold text-orange-600">
                            {entry.current_streak} 🔥
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>

        {/* Motivational Message */}
        <div className="mt-8 card bg-gradient-to-r from-primary-500 to-primary-600 text-white">
          <div className="text-center">
            <h3 className="text-xl font-bold mb-2">Keep Climbing! 🚀</h3>
            <p className="text-primary-100">
              Take more quizzes to improve your ranking and earn badges!
            </p>
          </div>
        </div>
      </main>
    </div>
  );
};

export default Leaderboard;

// Made with Bob
