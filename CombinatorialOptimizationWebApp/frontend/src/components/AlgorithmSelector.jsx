import React from 'react';

const AlgorithmSelector = ({ problem, methods, selectedMethod, onMethodChange }) => {
  const getMethodDescription = (method) => {
    const descriptions = {
      // TSP methods
      'greedy': 'Nearest neighbor greedy algorithm - fast but not optimal',
      'greedy_2opt': 'Greedy with 2-opt improvement - better quality',
      'greedy_closest_insertion': 'Closest insertion heuristic - good for small instances',
      'dp_held_karp': 'Held-Karp DP - exact solution (≤20 cities)',
      'dp_approximation': 'DP-based approximation for larger instances',
      
      // Knapsack methods
      'greedy_value': 'Greedy by highest value first',
      'greedy_density': 'Greedy by value density (value/weight ratio)',
      'greedy_weight': 'Greedy by lowest weight first',
      'greedy_hybrid': 'Try all greedy strategies and pick best',
      'dp': 'Dynamic programming - exact solution',
      'dp_optimized': 'Space-optimized dynamic programming',
      'dp_fractional': 'Fractional knapsack (greedy, optimal)',
      
      // Matching methods
      'greedy_max_weight': 'Greedy by highest weight edges first',
      'greedy_max_cardinality': 'Greedy for maximum cardinality',
      'greedy_random': 'Random greedy matching',
      'greedy_hybrid': 'Try all greedy strategies and pick best'
    };
    
    return descriptions[method.name] || method.description || 'No description available';
  };

  const getComplexityColor = (complexity) => {
    if (complexity.includes('O(n)') || complexity.includes('O(E)')) {
      return 'text-green-600 bg-green-100';
    } else if (complexity.includes('O(n²)') || complexity.includes('O(E log E)')) {
      return 'text-yellow-600 bg-yellow-100';
    } else if (complexity.includes('O(n²2ⁿ)') || complexity.includes('O(nW)')) {
      return 'text-red-600 bg-red-100';
    }
    return 'text-gray-600 bg-gray-100';
  };

  return (
    <div className="space-y-4">
      <div>
        <label className="form-label">
          Select Algorithm
        </label>
        <select
          value={selectedMethod}
          onChange={(e) => onMethodChange(e.target.value)}
          className="form-select"
        >
          <option value="">Choose an algorithm...</option>
          {methods.map((method) => (
            <option key={method.name} value={method.name}>
              {method.name.replace(/_/g, ' ').toUpperCase()}
            </option>
          ))}
        </select>
      </div>

      {selectedMethod && (
        <div className="bg-gray-50 rounded-lg p-4">
          {(() => {
            const method = methods.find(m => m.name === selectedMethod);
            if (!method) return null;

            return (
              <div className="space-y-3">
                <div>
                  <h4 className="font-medium text-gray-900">
                    {method.name.replace(/_/g, ' ').toUpperCase()}
                  </h4>
                  <p className="text-sm text-gray-600 mt-1">
                    {getMethodDescription(method)}
                  </p>
                </div>

                <div className="flex flex-wrap gap-2">
                  <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getComplexityColor(method.complexity)}`}>
                    {method.complexity}
                  </span>
                  
                  {method.optimal && (
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                      Optimal
                    </span>
                  )}
                  
                  {method.note && (
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                      {method.note}
                    </span>
                  )}
                </div>

                {method.note && (
                  <div className="text-xs text-gray-500 bg-blue-50 p-2 rounded">
                    <strong>Note:</strong> {method.note}
                  </div>
                )}
              </div>
            );
          })()}
        </div>
      )}

      {methods.length === 0 && (
        <div className="text-center py-4 text-gray-500">
          <p>No algorithms available for {problem.toUpperCase()}</p>
        </div>
      )}
    </div>
  );
};

export default AlgorithmSelector;
