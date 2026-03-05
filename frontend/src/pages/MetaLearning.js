import React, { useState } from 'react';
import axios from 'axios';

function MetaLearning() {
  const [similarTasks, setSimilarTasks] = useState([]);
  const [suggestion, setSuggestion] = useState(null);
  const [loading, setLoading] = useState(false);
  const [datasetId, setDatasetId] = useState('');

  const handleFindSimilar = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.post(
        `${process.env.REACT_APP_API_URL || 'http://localhost:8002'}/find-similar-tasks`,
        { dataset_id: datasetId, k: 5 },
        {
          headers: { Authorization: `Bearer ${token}` }
        }
      );
      setSimilarTasks(response.data);
    } catch (error) {
      console.error('Failed to find similar tasks:', error);
      alert('Failed: ' + (error.response?.data?.detail || error.message));
    } finally {
      setLoading(false);
    }
  };

  const handleGetSuggestion = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.post(
        `${process.env.REACT_APP_API_URL || 'http://localhost:8002'}/suggest-model`,
        { dataset_id: datasetId },
        {
          headers: { Authorization: `Bearer ${token}` }
        }
      );
      setSuggestion(response.data);
    } catch (error) {
      console.error('Failed to get suggestion:', error);
      alert('Failed: ' + (error.response?.data?.detail || error.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-8 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Similarity-Based Meta Learning</h1>

      {/* Input Form */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Analyze Dataset</h2>
        <form className="space-y-4">
          <div>
            <label className="block text-gray-700 text-sm font-semibold mb-2">Dataset ID</label>
            <input
              type="text"
              value={datasetId}
              onChange={(e) => setDatasetId(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              required
            />
          </div>
          <div className="flex gap-4">
            <button
              type="button"
              onClick={handleFindSimilar}
              disabled={loading || !datasetId}
              className="bg-purple-500 hover:bg-purple-600 text-white font-bold py-2 px-6 rounded-lg disabled:opacity-50"
            >
              Find Similar Tasks
            </button>
            <button
              type="button"
              onClick={handleGetSuggestion}
              disabled={loading || !datasetId}
              className="bg-green-500 hover:bg-green-600 text-white font-bold py-2 px-6 rounded-lg disabled:opacity-50"
            >
              Get Model Suggestion
            </button>
          </div>
        </form>
      </div>

      {/* Similar Tasks */}
      {similarTasks.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6 mb-8">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Similar Tasks</h2>
          <div className="space-y-4">
            {similarTasks.map((task, idx) => (
              <div key={idx} className="border border-gray-200 rounded p-4 hover:bg-gray-50">
                <div className="flex justify-between items-start">
                  <div>
                    <p className="font-semibold text-gray-800">{task.model_name}</p>
                    <p className="text-sm text-gray-600">Task ID: {task.task_id}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-gray-600">Similarity</p>
                    <p className="text-lg font-bold text-blue-600">{(task.similarity_score * 100).toFixed(1)}%</p>
                  </div>
                </div>
                <div className="mt-2 grid grid-cols-2 gap-2 text-sm">
                  <div>
                    <span className="text-gray-600">Accuracy:</span>
                    <span className="ml-2 font-semibold">{(task.metrics.accuracy * 100).toFixed(1)}%</span>
                  </div>
                  <div>
                    <span className="text-gray-600">F1 Score:</span>
                    <span className="ml-2 font-semibold">{(task.metrics.f1_score * 100).toFixed(1)}%</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Suggestion */}
      {suggestion && (
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Model Recommendation</h2>
          <div className="space-y-4">
            <div className="bg-gradient-to-r from-blue-50 to-purple-50 rounded p-6">
              <p className="text-gray-600 text-sm mb-2">Recommended Model</p>
              <p className="text-3xl font-bold text-blue-600 mb-2">{suggestion.recommended_model}</p>
              <div className="flex justify-between items-center">
                <p className="text-gray-600">Confidence: {(suggestion.confidence * 100).toFixed(0)}%</p>
                <p className="text-gray-600">Based on {suggestion.similar_tasks_count} similar tasks</p>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default MetaLearning;
