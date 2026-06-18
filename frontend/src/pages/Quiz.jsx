import { useState, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { quizAPI } from '../utils/api';

const Quiz = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const quizConfig = location.state;

  const [quiz, setQuiz] = useState(null);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [userAnswers, setUserAnswers] = useState([]); // Store all answers
  const [showExplanation, setShowExplanation] = useState(false);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    loadQuiz();
  }, []);

  const loadQuiz = async () => {
    try {
      setLoading(true);
      let response;
      
      if (quizConfig?.daily) {
        response = await quizAPI.getDailyQuiz();
      } else {
        response = await quizAPI.getQuizByCategory(quizConfig);
      }
      
      setQuiz(response.data);
      setLoading(false);
    } catch (error) {
      setError(error.response?.data?.detail || 'Failed to load quiz');
      setLoading(false);
    }
  };

  const handleAnswerSelect = (answerId) => {
    if (showExplanation) return;
    setSelectedAnswer(answerId);
  };

  const handleSubmitAnswer = () => {
    if (!selectedAnswer) {
      alert('Please select an answer');
      return;
    }

    const currentQuestion = quiz.questions[currentQuestionIndex];
    
    // Store the answer
    setUserAnswers([...userAnswers, {
      question_id: currentQuestion.id,
      answer_id: selectedAnswer,
      time_taken_seconds: 0
    }]);

    setShowExplanation(true);
  };

  const handleNextQuestion = async () => {
    if (currentQuestionIndex < quiz.questions.length - 1) {
      // Move to next question
      setCurrentQuestionIndex(currentQuestionIndex + 1);
      setSelectedAnswer(null);
      setShowExplanation(false);
    } else {
      // Quiz completed - submit all answers to backend
      await submitQuiz();
    }
  };

  const submitQuiz = async () => {
    try {
      setSubmitting(true);
      
      // Submit all answers to backend
      const response = await quizAPI.submitAnswer({
        quiz_id: quiz.quiz_id,
        answers: userAnswers
      });

      const result = response.data;
      
      // Calculate score out of 100
      const pointsPerQuestion = 100 / quiz.questions.length;
      const score = result.correct_answers * pointsPerQuestion;

      // Navigate to results
      navigate('/results', {
        state: {
          score: Math.round(score),
          totalQuestions: result.total_questions,
          totalPoints: 100,
          correctAnswers: result.correct_answers,
          percentage: result.percentage,
          streakUpdated: result.streak_updated,
          newStreak: result.new_streak,
          badgesEarned: result.badges_earned
        }
      });
    } catch (error) {
      console.error('Failed to submit quiz:', error);
      setError('Failed to submit quiz. Please try again.');
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading quiz...</p>
        </div>
      </div>
    );
  }

  if (submitting) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Submitting your answers...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="card max-w-md text-center">
          <div className="text-6xl mb-4">❌</div>
          <h2 className="text-2xl font-bold text-gray-800 mb-2">Error</h2>
          <p className="text-gray-600 mb-4">{error}</p>
          <button onClick={() => navigate('/dashboard')} className="btn-primary">
            Back to Dashboard
          </button>
        </div>
      </div>
    );
  }

  if (!quiz) return null;

  const currentQuestion = quiz.questions[currentQuestionIndex];
  const progress = ((currentQuestionIndex + 1) / quiz.questions.length) * 100;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <h1 className="text-xl font-bold text-primary-600">🧙‍♂️ Quizzard</h1>
            <div className="flex items-center space-x-4">
              <span className="text-gray-600">
                Question {currentQuestionIndex + 1} of {quiz.questions.length}
              </span>
            </div>
          </div>
          {/* Progress Bar */}
          <div className="mt-4 bg-gray-200 rounded-full h-2">
            <div
              className="bg-primary-600 h-2 rounded-full transition-all duration-300"
              style={{ width: `${progress}%` }}
            ></div>
          </div>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="card">
          {/* Question */}
          <div className="mb-6">
            <div className="flex items-center justify-between mb-4">
              <span className="inline-block px-3 py-1 bg-primary-100 text-primary-800 rounded-full text-sm font-medium">
                {currentQuestion.category}
              </span>
              <span className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                currentQuestion.difficulty === 'easy' ? 'bg-green-100 text-green-800' :
                currentQuestion.difficulty === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                'bg-red-100 text-red-800'
              }`}>
                {currentQuestion.difficulty.charAt(0).toUpperCase() + currentQuestion.difficulty.slice(1)} • {Math.round(100 / quiz.questions.length)} pts
              </span>
            </div>
            <h2 className="text-2xl font-bold text-gray-800 mb-6">
              {currentQuestion.question_text}
            </h2>
          </div>

          {/* Answers */}
          <div className="space-y-3 mb-6">
            {currentQuestion.answers.map((answer) => {
              const isSelected = selectedAnswer === answer.id;
              const isCorrect = answer.is_correct;
              const showCorrect = showExplanation && isCorrect;
              const showIncorrect = showExplanation && isSelected && !isCorrect;

              return (
                <button
                  key={answer.id}
                  onClick={() => handleAnswerSelect(answer.id)}
                  disabled={showExplanation}
                  className={`w-full text-left p-4 rounded-lg border-2 transition-all ${
                    showCorrect
                      ? 'border-green-500 bg-green-50'
                      : showIncorrect
                      ? 'border-red-500 bg-red-50'
                      : isSelected
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-gray-200 hover:border-gray-300'
                  } ${showExplanation ? 'cursor-not-allowed' : 'cursor-pointer'}`}
                >
                  <div className="flex items-center justify-between">
                    <span className="font-medium text-gray-800">{answer.answer_text}</span>
                    {showCorrect && <span className="text-2xl">✅</span>}
                    {showIncorrect && <span className="text-2xl">❌</span>}
                  </div>
                </button>
              );
            })}
          </div>

          {/* Explanation */}
          {showExplanation && (
            <div className="mb-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">
              <h3 className="font-bold text-blue-900 mb-2">💡 Explanation</h3>
              <p className="text-blue-800">
                {currentQuestion.answers.find(a => a.is_correct)?.explanation || 'No explanation available.'}
              </p>
            </div>
          )}

          {/* Action Buttons */}
          <div className="flex justify-end space-x-4">
            {!showExplanation ? (
              <button
                onClick={handleSubmitAnswer}
                disabled={!selectedAnswer}
                className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Submit Answer
              </button>
            ) : (
              <button onClick={handleNextQuestion} className="btn-primary">
                {currentQuestionIndex < quiz.questions.length - 1 ? 'Next Question →' : 'Finish Quiz'}
              </button>
            )}
          </div>
        </div>
      </main>
    </div>
  );
};

export default Quiz;

// Made with Bob
