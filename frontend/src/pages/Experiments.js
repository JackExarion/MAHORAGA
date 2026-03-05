import React, { useState } from 'react';
import axios from 'axios';

function Experiments() {
  const [experiments, setExperiments] = useState([]);
  const [newExp, setNewExp] = useState({
    datasetId: '',
    modelName: 'RandomForest',
    accuracy: 0,
    f1Score: 0
  });

  const handleCreateExperiment = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.post(
        `${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/experiments`,
        newExp,
        {
          headers: { Authorization: `Bearer ${token}` }
        }
      );
      setExperiments([...experiments, response.data]);
      setNewExp({ datasetId: '', modelName: 'RandomForest', accuracy: 0, f1Score: 0 });
    } catch (error) {
      console.error('Failed to create experiment:', error);
    }
  };

  return (
    <div className="p-8 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Experiments</h1>

      {/* Create Experiment Form */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Create New Experiment</h2>
        <form onSubmit={handleCreateExperiment} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Dataset ID</label>
              <input
                type="text"
                value={newExp.datasetId}
                onChange={(e) => setNewExp({ ...newExp, datasetId: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                required
              />
            </div>
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Model</label>
              <select
                value={newExp.modelName}
                onChange={(e) => setNewExp({ ...newExp, modelName: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              >
                <option>RandomForest</option>
                <option>GradientBoosting</option>
                <option>SVM</option>
                <option>MLP</option>
              </select>
            </div>
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">Accuracy</label>
              <input
                type="number"
                step="0.01"
                min="0"
                max="1"
                value={newExp.accuracy}
                onChange={(e) => setNewExp({ ...newExp, accuracy: parseFloat(e.target.value) })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              />
            </div>
            <div>
              <label className="block text-gray-700 text-sm font-semibold mb-2">F1 Score</label>
              <input
                type="number"
                step="0.01"
                min="0"
                max="1"
                value={newExp.f1Score}
                onChange={(e) => setNewExp({ ...newExp, f1Score: parseFloat(e.target.value) })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>
          <button
            type="submit"
            className="bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-6 rounded-lg"
          >
            Create Experiment
          </button>
        </form>
      </div>

      {/* Experiments List */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">All Experiments</h2>
        {experiments.length === 0 ? (
          <p className="text-gray-500">No experiments yet</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-gray-100">
                <tr>
                  <th className="px-4 py-2 text-left">ID</th>
                  <th className="px-4 py-2 text-left">Dataset</th>
                  <th className="px-4 py-2 text-left">Model</th>
                  <th className="px-4 py-2 text-left">Accuracy</th>
                  <th className="px-4 py-2 text-left">F1 Score</th>
                </tr>
              </thead>
              <tbody>
                {experiments.map((exp, idx) => (
                  <tr key={idx} className="border-b hover:bg-gray-50">
                    <td className="px-4 py-2">{exp.id}</td>
                    <td className="px-4 py-2">{exp.datasetId}</td>
                    <td className="px-4 py-2">{exp.modelName}</td>
                    <td className="px-4 py-2">{(exp.accuracy * 100).toFixed(1)}%</td>
                    <td className="px-4 py-2">{(exp.f1Score * 100).toFixed(1)}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Experiments;
