import React, { useState, useEffect } from 'react';
import AlgorithmSelector from './components/AlgorithmSelector';
import DatasetUploader from './components/DatasetUploader';
import ResultsTable from './components/ResultsTable';
import GraphVisualizer from './components/GraphVisualizer';
import Charts from './components/Charts';
import api from './services/api';

function App() {
  const [selectedProblem, setSelectedProblem] = useState('tsp');
  const [selectedMethod, setSelectedMethod] = useState('');
  const [selectedDataset, setSelectedDataset] = useState(null);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [availableDatasets, setAvailableDatasets] = useState([]);
  const [availableMethods, setAvailableMethods] = useState([]);

  // Load available datasets and methods when problem changes
  useEffect(() => {
    const loadProblemData = async () => {
      try {
        const [datasetsResponse, methodsResponse] = await Promise.all([
          api.getDatasets(selectedProblem),
          api.getMethods(selectedProblem)
        ]);
        
        setAvailableDatasets(datasetsResponse.datasets || []);
        setAvailableMethods(methodsResponse.methods || []);
        
        // Reset selections
        setSelectedMethod('');
        setSelectedDataset(null);
        setResults(null);
        setError(null);
      } catch (err) {
        setError(`Failed to load ${selectedProblem} data: ${err.message}`);
      }
    };

    loadProblemData();
  }, [selectedProblem]);

  const handleRunExperiment = async () => {
    if (!selectedMethod || !selectedDataset) {
      setError('Please select both a method and a dataset');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const result = await api.solveProblem(selectedProblem, selectedMethod, selectedDataset);
      setResults(result);
    } catch (err) {
      setError(`Failed to solve ${selectedProblem}: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateSampleDataset = async () => {
    setLoading(true);
    setError(null);

    try {
      const params = getSampleDatasetParams();
      await api.createSampleDataset(selectedProblem, params);
      
      // Reload datasets
      const datasetsResponse = await api.getDatasets(selectedProblem);
      setAvailableDatasets(datasetsResponse.datasets || []);
    } catch (err) {
      setError(`Failed to create sample dataset: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const getSampleDatasetParams = () => {
    switch (selectedProblem) {
      case 'tsp':
        return { num_cities: 10 };
      case 'knapsack':
        return { num_items: 10 };
      case 'matching':
        return { num_vertices: 10 };
      default:
        return {};
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                Combinatorial Optimization Playground
              </h1>
              <p className="mt-2 text-gray-600">
                Solve TSP, Knapsack, and Matching problems with various algorithms
              </p>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-sm text-gray-500">Problem:</span>
              <select
                value={selectedProblem}
                onChange={(e) => setSelectedProblem(e.target.value)}
                className="form-select w-32"
              >
                <option value="tsp">TSP</option>
                <option value="knapsack">Knapsack</option>
                <option value="matching">Matching</option>
              </select>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Panel - Controls */}
          <div className="lg:col-span-1 space-y-6">
            {/* Algorithm Selector */}
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">
                Algorithm Selection
              </h2>
              <AlgorithmSelector
                problem={selectedProblem}
                methods={availableMethods}
                selectedMethod={selectedMethod}
                onMethodChange={setSelectedMethod}
              />
            </div>

            {/* Dataset Management */}
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">
                Dataset Management
              </h2>
              <DatasetUploader
                problem={selectedProblem}
                datasets={availableDatasets}
                selectedDataset={selectedDataset}
                onDatasetChange={setSelectedDataset}
                onCreateSample={handleCreateSampleDataset}
                loading={loading}
              />
            </div>

            {/* Run Button */}
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <button
                onClick={handleRunExperiment}
                disabled={loading || !selectedMethod || !selectedDataset}
                className="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? (
                  <div className="flex items-center justify-center">
                    <div className="loading-spinner mr-2"></div>
                    Running...
                  </div>
                ) : (
                  'Run Experiment'
                )}
              </button>
            </div>
          </div>

          {/* Right Panel - Results */}
          <div className="lg:col-span-2 space-y-6">
            {/* Error Display */}
            {error && (
              <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                <div className="flex">
                  <div className="flex-shrink-0">
                    <svg className="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                      <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                    </svg>
                  </div>
                  <div className="ml-3">
                    <h3 className="text-sm font-medium text-red-800">Error</h3>
                    <div className="mt-2 text-sm text-red-700">{error}</div>
                  </div>
                </div>
              </div>
            )}

            {/* Results Table */}
            {results && (
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  Results
                </h2>
                <ResultsTable
                  problem={selectedProblem}
                  results={results}
                />
              </div>
            )}

            {/* Charts */}
            {results && (
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  Performance Metrics
                </h2>
                <Charts
                  problem={selectedProblem}
                  results={results}
                />
              </div>
            )}

            {/* Graph Visualization */}
            {results && selectedProblem === 'tsp' && (
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  TSP Path Visualization
                </h2>
                <GraphVisualizer
                  problem={selectedProblem}
                  results={results}
                  dataset={selectedDataset}
                />
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="text-center text-gray-500 text-sm">
            <p>Combinatorial Optimization Web Application - Built with FastAPI and React</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
