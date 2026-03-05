import React, { useState } from 'react';
import axios from 'axios';

function Optimization() {
  const [optimizationResults, setOptimizationResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [params, setParams] = useState({
    datasetId: '',
    modelName: 'RandomForest',
    nTrials: 20
  });

  const handleOptimize = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.post(
        `${process.env.REACT_APP_API_URL || 'http://localhost:8001'}/optimize`,
        {
          dataset_id: params.datasetId,
          model_name: params.modelName,
          n_trials: parseInt(params.nTrials)
        },
        {
          headers: { Authorization: `Bearer ${token}` }
        }
      );
      setOptimizationResults(response.data);
    } catch (error) {
      console.error('Optimization failed:', error);
      alert('Optimization failed: ' + (error.response?.data?.detail || error.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-8 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Hyperparameter Optimization</h1>

      {/* Optimization Form */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Run Optimization</h2>
        <form onSubmit={handleOptimize} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Dataset ID</label>
              <input
                type="text"
                value={params.datasetId}
                onChange={(e) => setParams({ ...params, datasetId: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                required
              />
            </div>
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Model</label>
              <select
                value={params.modelName}
                onChange={(e) => setParams({ ...params, modelName: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              >
                <option>RandomForest</option>
                <option>GradientBoosting</option>
                <option>SVM</option>
                <option>MLP</option>
              </select>
            </div>
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Trials</label>
              <input
                type="number"
                min="5"
                max="100"
                value={params.nTrials}
                onChange={(e) => setParams({ ...params, nTrials: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>
          <button
            type="submit"
            disabled={loading}
            className="bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-6 rounded-lg disabled:opacity-50"
          >
            {loading ? 'Optimizing...' : 'Start Optimization'}
          </button>
        </form>
      </div>

      {/* Results */}
      {optimizationResults && (
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Optimization Results</h2>
          <div className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="bg-blue-50 rounded p-4">
                <p className="text-gray-600 text-sm">Best Score</p>
                <p className="text-2xl font-bold text-blue-600">{(optimizationResults.best_score * 100).toFixed(2)}%</p>
              </div>
              <div className="bg-green-50 rounded p-4">
                <p className="text-gray-600 text-sm">Trials Completed</p>
                <p className="text-2xl font-bold text-green-600">{optimizationResults.n_trials}</p>
              </div>
            </div>
            <div className="bg-gray-50 rounded p-4">
              <p className="text-gray-700 font-semibold mb-2">Best Parameters:</p>
              <pre className="bg-white rounded p-2 text-sm overflow-x-auto">
                {JSON.stringify(optimizationResults.best_params, null, 2)}
              </pre>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default Optimization;
