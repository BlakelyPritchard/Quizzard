import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { userAPI } from '../utils/api';

const Profile = () => {
  const navigate = useNavigate();
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [badges, setBadges] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProfileData();
  }, []);

  const loadProfileData = async () => {
    try {
      const [statsRes, badgesRes] = await Promise.all([
        userAPI.getStats(),
        userAPI.getBadges(),
      ]);
      setStats(statsRes.data);
      setBadges(badgesRes.data);
      setLoading(false);
    } catch (error) {
      console.error('Failed to load profile:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading profile...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <h1 className="text-2xl font-bold text-primary-600">👤 Profile</h1>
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
        {/* User Info Card */}
        <div className="card mb-8">
          <div className="flex items-center space-x-6">
            <div className="w-24 h-24 bg-primary-600 rounded-full flex items-center justify-center text-white text-4xl font-bold">
              {user?.name?.charAt(0).toUpperCase()}
            </div>
            <div className="flex-1">
              <h2 className="text-3xl font-bold text-gray-800 mb-1">{user?.name}</h2>
              <p className="text-gray-600 mb-2">{user?.email}</p>
              {user?.team && (
                <span className="inline-block px-3 py-1 bg-primary-100 text-primary-800 rounded-full text-sm font-medium">
                  Team: {user.team}
                </span>
              )}
            </div>
          </div>
        </div>

        {/* Stats Grid */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="card text-center">
              <div className="text-4xl mb-2">⭐</div>
              <div className="text-2xl font-bold text-primary-600 mb-1">
                {stats.total_points}
              </div>
              <div className="text-sm text-gray-600">Total Points</div>
            </div>
            <div className="card text-center">
              <div className="text-4xl mb-2">🔥</div>
              <div className="text-2xl font-bold text-orange-600 mb-1">
                {stats.current_streak}
              </div>
              <div className="text-sm text-gray-600">Current Streak</div>
            </div>
            <div className="card text-center">
              <div className="text-4xl mb-2">🏅</div>
              <div className="text-2xl font-bold text-green-600 mb-1">
                {stats.longest_streak}
              </div>
              <div className="text-sm text-gray-600">Longest Streak</div>
            </div>
            <div className="card text-center">
              <div className="text-4xl mb-2">🎖️</div>
              <div className="text-2xl font-bold text-purple-600 mb-1">
                {stats.badges_count}
              </div>
              <div className="text-sm text-gray-600">Badges Earned</div>
            </div>
          </div>
        )}

        {/* Badges Section */}
        <div className="card">
          <h3 className="text-2xl font-bold text-gray-800 mb-6">🏆 Badges</h3>
          {badges.length === 0 ? (
            <div className="text-center py-12">
              <div className="text-6xl mb-4">🎯</div>
              <p className="text-gray-600 mb-4">No badges earned yet</p>
              <p className="text-sm text-gray-500">
                Complete quizzes and achieve milestones to earn badges!
              </p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {badges.map((badge) => (
                <div
                  key={badge.id}
                  className="p-4 bg-gradient-to-br from-primary-50 to-purple-50 rounded-lg border-2 border-primary-200"
                >
                  <div className="text-center">
                    <div className="text-5xl mb-2">{badge.icon_emoji}</div>
                    <h4 className="font-bold text-gray-800 mb-1">{badge.name}</h4>
                    <p className="text-sm text-gray-600 mb-2">{badge.description}</p>
                    <p className="text-xs text-gray-500">
                      Earned: {new Date(badge.earned_at).toLocaleDateString()}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Activity Summary */}
        {stats && (
          <div className="card mt-8 bg-gradient-to-r from-primary-500 to-primary-600 text-white">
            <div className="text-center">
              <h3 className="text-2xl font-bold mb-4">Keep Up the Great Work! 🚀</h3>
              <div className="grid grid-cols-3 gap-4">
                <div>
                  <div className="text-3xl font-bold">{stats.quizzes_taken || 0}</div>
                  <div className="text-sm text-primary-100">Quizzes Taken</div>
                </div>
                <div>
                  <div className="text-3xl font-bold">{stats.correct_answers || 0}</div>
                  <div className="text-sm text-primary-100">Correct Answers</div>
                </div>
                <div>
                  <div className="text-3xl font-bold">
                    {stats.accuracy ? `${Math.round(stats.accuracy)}%` : '0%'}
                  </div>
                  <div className="text-sm text-primary-100">Accuracy</div>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
};

export default Profile;

// Made with Bob
