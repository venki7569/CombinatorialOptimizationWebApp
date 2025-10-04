import React from 'react';

const ResultsTable = ({ problem, results }) => {
  const formatValue = (value, type = 'number') => {
    if (value === null || value === undefined) return 'N/A';
    
    switch (type) {
      case 'time':
        return `${(value * 1000).toFixed(2)} ms`;
      case 'percentage':
        return `${(value * 100).toFixed(2)}%`;
      case 'boolean':
        return value ? 'Yes' : 'No';
      case 'integer':
        return Math.round(value).toLocaleString();
      default:
        return typeof value === 'number' ? value.toFixed(4) : value.toString();
    }
  };

  const getProblemSpecificResults = () => {
    switch (problem) {
      case 'tsp':
        return (
          <div className="space-y-4">
            <div>
              <h4 className="font-medium text-gray-900 mb-2">TSP Solution</h4>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-600 mb-2">
                  <strong>Path:</strong> {results.solution?.join(' → ') || 'N/A'}
                </p>
                <p className="text-sm text-gray-600">
                  <strong>Total Distance:</strong> {formatValue(results.cost)}
                </p>
              </div>
            </div>
            
            <div className="table-container">
              <table className="table">
                <thead className="table-header">
                  <tr>
                    <th className="table-header-cell">Metric</th>
                    <th className="table-header-cell">Value</th>
                    <th className="table-header-cell">Description</th>
                  </tr>
                </thead>
                <tbody className="table-body">
                  <tr className="table-row">
                    <td className="table-cell font-medium">Total Distance</td>
                    <td className="table-cell">{formatValue(results.cost)}</td>
                    <td className="table-cell">Total distance of the tour</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Number of Cities</td>
                    <td className="table-cell">{formatValue(results.metrics?.num_cities, 'integer')}</td>
                    <td className="table-cell">Number of cities in the tour</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Execution Time</td>
                    <td className="table-cell">{formatValue(results.execution_time, 'time')}</td>
                    <td className="table-cell">Time taken to find solution</td>
                  </tr>
                  {results.metrics?.optimal_cost && (
                    <tr className="table-row">
                      <td className="table-cell font-medium">Optimal Cost</td>
                      <td className="table-cell">{formatValue(results.metrics.optimal_cost)}</td>
                      <td className="table-cell">Known optimal solution cost</td>
                    </tr>
                  )}
                  {results.metrics?.optimality_gap !== undefined && (
                    <tr className="table-row">
                      <td className="table-cell font-medium">Optimality Gap</td>
                      <td className="table-cell">
                        <span className={results.metrics.optimality_gap < 0.01 ? 'status-success' : 'status-warning'}>
                          {formatValue(results.metrics.optimality_gap, 'percentage')}
                        </span>
                      </td>
                      <td className="table-cell">Gap from optimal solution</td>
                    </tr>
                  )}
                  {results.metrics?.is_optimal !== undefined && (
                    <tr className="table-row">
                      <td className="table-cell font-medium">Is Optimal</td>
                      <td className="table-cell">
                        <span className={results.metrics.is_optimal ? 'status-success' : 'status-warning'}>
                          {formatValue(results.metrics.is_optimal, 'boolean')}
                        </span>
                      </td>
                      <td className="table-cell">Whether solution is optimal</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        );

      case 'knapsack':
        return (
          <div className="space-y-4">
            <div>
              <h4 className="font-medium text-gray-900 mb-2">Knapsack Solution</h4>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-600 mb-2">
                  <strong>Selected Items:</strong> {results.solution?.join(', ') || 'N/A'}
                </p>
                <p className="text-sm text-gray-600">
                  <strong>Total Value:</strong> {formatValue(results.total_value)}
                </p>
                <p className="text-sm text-gray-600">
                  <strong>Total Weight:</strong> {formatValue(results.total_weight)}
                </p>
              </div>
            </div>
            
            <div className="table-container">
              <table className="table">
                <thead className="table-header">
                  <tr>
                    <th className="table-header-cell">Metric</th>
                    <th className="table-header-cell">Value</th>
                    <th className="table-header-cell">Description</th>
                  </tr>
                </thead>
                <tbody className="table-body">
                  <tr className="table-row">
                    <td className="table-cell font-medium">Total Value</td>
                    <td className="table-cell">{formatValue(results.total_value)}</td>
                    <td className="table-cell">Total value of selected items</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Total Weight</td>
                    <td className="table-cell">{formatValue(results.total_weight)}</td>
                    <td className="table-cell">Total weight of selected items</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Items Selected</td>
                    <td className="table-cell">{formatValue(results.metrics?.num_items_selected, 'integer')}</td>
                    <td className="table-cell">Number of items in solution</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Capacity Utilization</td>
                    <td className="table-cell">
                      <span className={results.metrics?.capacity_utilization > 0.9 ? 'status-success' : 'status-info'}>
                        {formatValue(results.metrics?.capacity_utilization, 'percentage')}
                      </span>
                    </td>
                    <td className="table-cell">Percentage of capacity used</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Is Feasible</td>
                    <td className="table-cell">
                      <span className={results.metrics?.is_feasible ? 'status-success' : 'status-error'}>
                        {formatValue(results.metrics?.is_feasible, 'boolean')}
                      </span>
                    </td>
                    <td className="table-cell">Whether solution respects capacity</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Execution Time</td>
                    <td className="table-cell">{formatValue(results.execution_time, 'time')}</td>
                    <td className="table-cell">Time taken to find solution</td>
                  </tr>
                  {results.metrics?.optimal_value && (
                    <tr className="table-row">
                      <td className="table-cell font-medium">Optimal Value</td>
                      <td className="table-cell">{formatValue(results.metrics.optimal_value)}</td>
                      <td className="table-cell">Known optimal solution value</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        );

      case 'matching':
        return (
          <div className="space-y-4">
            <div>
              <h4 className="font-medium text-gray-900 mb-2">Matching Solution</h4>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-600 mb-2">
                  <strong>Matching Edges:</strong> {results.solution?.map(edge => `(${edge[0]}, ${edge[1]})`).join(', ') || 'N/A'}
                </p>
                <p className="text-sm text-gray-600">
                  <strong>Total Weight:</strong> {formatValue(results.total_weight)}
                </p>
              </div>
            </div>
            
            <div className="table-container">
              <table className="table">
                <thead className="table-header">
                  <tr>
                    <th className="table-header-cell">Metric</th>
                    <th className="table-header-cell">Value</th>
                    <th className="table-header-cell">Description</th>
                  </tr>
                </thead>
                <tbody className="table-body">
                  <tr className="table-row">
                    <td className="table-cell font-medium">Total Weight</td>
                    <td className="table-cell">{formatValue(results.total_weight)}</td>
                    <td className="table-cell">Total weight of matching</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Number of Matches</td>
                    <td className="table-cell">{formatValue(results.metrics?.num_matches, 'integer')}</td>
                    <td className="table-cell">Number of edges in matching</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Matching Size</td>
                    <td className="table-cell">{formatValue(results.metrics?.matching_size, 'integer')}</td>
                    <td className="table-cell">Size of the matching</td>
                  </tr>
                  <tr className="table-row">
                    <td className="table-cell font-medium">Execution Time</td>
                    <td className="table-cell">{formatValue(results.execution_time, 'time')}</td>
                    <td className="table-cell">Time taken to find solution</td>
                  </tr>
                  {results.metrics?.optimal_weight && (
                    <tr className="table-row">
                      <td className="table-cell font-medium">Optimal Weight</td>
                      <td className="table-cell">{formatValue(results.metrics.optimal_weight)}</td>
                      <td className="table-cell">Known optimal solution weight</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        );

      default:
        return (
          <div className="text-center py-4 text-gray-500">
            <p>No results to display for {problem}</p>
          </div>
        );
    }
  };

  return (
    <div>
      {getProblemSpecificResults()}
    </div>
  );
};

export default ResultsTable;
