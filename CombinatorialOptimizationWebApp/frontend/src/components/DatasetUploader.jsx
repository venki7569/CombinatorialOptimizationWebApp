import React, { useState } from 'react';
import api from '../services/api';

const DatasetUploader = ({ problem, datasets, selectedDataset, onDatasetChange, onCreateSample, loading }) => {
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [sampleParams, setSampleParams] = useState({});

  const handleLoadDataset = async (filename) => {
    try {
      const dataset = await api.loadDataset(problem, filename);
      onDatasetChange(dataset);
    } catch (error) {
      console.error('Failed to load dataset:', error);
    }
  };

  const handleCreateSample = async () => {
    try {
      await api.createSampleDataset(problem, sampleParams);
      setShowCreateForm(false);
      setSampleParams({});
      // Refresh datasets list
      window.location.reload();
    } catch (error) {
      console.error('Failed to create sample dataset:', error);
    }
  };

  const getSampleFormFields = () => {
    switch (problem) {
      case 'tsp':
        return (
          <div>
            <label className="form-label">Number of Cities</label>
            <input
              type="number"
              min="2"
              max="100"
              value={sampleParams.num_cities || 10}
              onChange={(e) => setSampleParams({ ...sampleParams, num_cities: parseInt(e.target.value) })}
              className="form-input"
            />
          </div>
        );
      case 'knapsack':
        return (
          <div>
            <label className="form-label">Number of Items</label>
            <input
              type="number"
              min="1"
              max="1000"
              value={sampleParams.num_items || 10}
              onChange={(e) => setSampleParams({ ...sampleParams, num_items: parseInt(e.target.value) })}
              className="form-input"
            />
          </div>
        );
      case 'matching':
        return (
          <div>
            <label className="form-label">Number of Vertices</label>
            <input
              type="number"
              min="2"
              max="100"
              value={sampleParams.num_vertices || 10}
              onChange={(e) => setSampleParams({ ...sampleParams, num_vertices: parseInt(e.target.value) })}
              className="form-input"
            />
          </div>
        );
      default:
        return null;
    }
  };

  const getDatasetInfo = (dataset) => {
    switch (problem) {
      case 'tsp':
        return {
          size: dataset.cities?.length || dataset.distance_matrix?.length || 'Unknown',
          type: 'Cities',
          optimal: dataset.optimal_cost ? `Optimal: ${dataset.optimal_cost}` : 'No optimal cost'
        };
      case 'knapsack':
        return {
          size: dataset.items?.length || dataset.values?.length || 'Unknown',
          type: 'Items',
          optimal: dataset.optimal_value ? `Optimal: ${dataset.optimal_value}` : 'No optimal value'
        };
      case 'matching':
        return {
          size: dataset.num_vertices || dataset.weights?.length || 'Unknown',
          type: 'Vertices',
          optimal: dataset.optimal_weight ? `Optimal: ${dataset.optimal_weight}` : 'No optimal weight'
        };
      default:
        return { size: 'Unknown', type: 'Unknown', optimal: 'Unknown' };
    }
  };

  return (
    <div className="space-y-4">
      {/* Dataset Selection */}
      <div>
        <label className="form-label">
          Select Dataset
        </label>
        <select
          value={selectedDataset?.name || ''}
          onChange={(e) => {
            const filename = e.target.value;
            if (filename) {
              handleLoadDataset(filename);
            } else {
              onDatasetChange(null);
            }
          }}
          className="form-select"
        >
          <option value="">Choose a dataset...</option>
          {datasets.map((filename) => (
            <option key={filename} value={filename}>
              {filename}
            </option>
          ))}
        </select>
      </div>

      {/* Selected Dataset Info */}
      {selectedDataset && (
        <div className="bg-blue-50 rounded-lg p-4">
          <h4 className="font-medium text-blue-900 mb-2">
            {selectedDataset.name || 'Selected Dataset'}
          </h4>
          <div className="text-sm text-blue-700 space-y-1">
            {(() => {
              const info = getDatasetInfo(selectedDataset);
              return (
                <>
                  <p><strong>Size:</strong> {info.size} {info.type}</p>
                  <p><strong>Optimal:</strong> {info.optimal}</p>
                  {selectedDataset.capacity && (
                    <p><strong>Capacity:</strong> {selectedDataset.capacity}</p>
                  )}
                </>
              );
            })()}
          </div>
        </div>
      )}

      {/* Create Sample Dataset */}
      <div className="border-t border-gray-200 pt-4">
        <div className="flex items-center justify-between mb-3">
          <h4 className="font-medium text-gray-900">Create Sample Dataset</h4>
          <button
            onClick={() => setShowCreateForm(!showCreateForm)}
            className="btn-secondary text-sm"
          >
            {showCreateForm ? 'Cancel' : 'Create Sample'}
          </button>
        </div>

        {showCreateForm && (
          <div className="bg-gray-50 rounded-lg p-4 space-y-4">
            {getSampleFormFields()}
            <div className="flex space-x-2">
              <button
                onClick={handleCreateSample}
                disabled={loading}
                className="btn-primary text-sm"
              >
                {loading ? 'Creating...' : 'Create Dataset'}
              </button>
              <button
                onClick={() => setShowCreateForm(false)}
                className="btn-secondary text-sm"
              >
                Cancel
              </button>
            </div>
          </div>
        )}
      </div>

      {/* Upload Custom Dataset (placeholder) */}
      <div className="border-t border-gray-200 pt-4">
        <h4 className="font-medium text-gray-900 mb-2">Upload Custom Dataset</h4>
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
          <p className="text-sm text-yellow-800">
            <strong>Coming Soon:</strong> Upload your own dataset files (JSON/CSV format)
          </p>
        </div>
      </div>

      {/* Dataset Format Info */}
      <div className="border-t border-gray-200 pt-4">
        <details className="group">
          <summary className="cursor-pointer text-sm font-medium text-gray-700 hover:text-gray-900">
            Dataset Format Information
          </summary>
          <div className="mt-2 text-xs text-gray-600 space-y-2">
            {problem === 'tsp' && (
              <div>
                <p><strong>TSP Format:</strong></p>
                <pre className="bg-gray-100 p-2 rounded text-xs overflow-x-auto">
{`{
  "cities": ["City1", "City2", ...],
  "coordinates": [[x1, y1], [x2, y2], ...],
  "distance_matrix": [[d11, d12, ...], ...],
  "name": "Dataset Name",
  "optimal_cost": 123.45
}`}
                </pre>
              </div>
            )}
            {problem === 'knapsack' && (
              <div>
                <p><strong>Knapsack Format:</strong></p>
                <pre className="bg-gray-100 p-2 rounded text-xs overflow-x-auto">
{`{
  "items": ["Item1", "Item2", ...],
  "values": [10, 20, ...],
  "weights": [5, 8, ...],
  "capacity": 100,
  "name": "Dataset Name",
  "optimal_value": 150
}`}
                </pre>
              </div>
            )}
            {problem === 'matching' && (
              <div>
                <p><strong>Matching Format:</strong></p>
                <pre className="bg-gray-100 p-2 rounded text-xs overflow-x-auto">
{`{
  "weights": [[w11, w12, ...], [w21, w22, ...], ...],
  "num_vertices": 10,
  "name": "Dataset Name",
  "optimal_weight": 200
}`}
                </pre>
              </div>
            )}
          </div>
        </details>
      </div>
    </div>
  );
};

export default DatasetUploader;
