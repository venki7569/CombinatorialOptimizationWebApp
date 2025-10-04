import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';
import { Line, Bar, Doughnut } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

const Charts = ({ problem, results }) => {
  const formatValue = (value, type = 'number') => {
    if (value === null || value === undefined) return 0;
    
    switch (type) {
      case 'time':
        return value * 1000; // Convert to milliseconds
      case 'percentage':
        return value * 100;
      default:
        return typeof value === 'number' ? value : 0;
    }
  };

  const getPerformanceData = () => {
    const metrics = results.metrics || {};
    
    switch (problem) {
      case 'tsp':
        return {
          labels: ['Total Distance', 'Execution Time (ms)', 'Optimality Gap (%)'],
          datasets: [{
            label: 'TSP Metrics',
            data: [
              formatValue(results.cost),
              formatValue(results.execution_time, 'time'),
              formatValue(metrics.optimality_gap, 'percentage')
            ],
            backgroundColor: [
              'rgba(59, 130, 246, 0.5)',
              'rgba(16, 185, 129, 0.5)',
              'rgba(245, 158, 11, 0.5)'
            ],
            borderColor: [
              'rgba(59, 130, 246, 1)',
              'rgba(16, 185, 129, 1)',
              'rgba(245, 158, 11, 1)'
            ],
            borderWidth: 1
          }]
        };

      case 'knapsack':
        return {
          labels: ['Total Value', 'Total Weight', 'Capacity Utilization (%)', 'Execution Time (ms)'],
          datasets: [{
            label: 'Knapsack Metrics',
            data: [
              formatValue(results.total_value),
              formatValue(results.total_weight),
              formatValue(metrics.capacity_utilization, 'percentage'),
              formatValue(results.execution_time, 'time')
            ],
            backgroundColor: [
              'rgba(34, 197, 94, 0.5)',
              'rgba(239, 68, 68, 0.5)',
              'rgba(168, 85, 247, 0.5)',
              'rgba(59, 130, 246, 0.5)'
            ],
            borderColor: [
              'rgba(34, 197, 94, 1)',
              'rgba(239, 68, 68, 1)',
              'rgba(168, 85, 247, 1)',
              'rgba(59, 130, 246, 1)'
            ],
            borderWidth: 1
          }]
        };

      case 'matching':
        return {
          labels: ['Total Weight', 'Number of Matches', 'Execution Time (ms)'],
          datasets: [{
            label: 'Matching Metrics',
            data: [
              formatValue(results.total_weight),
              formatValue(metrics.num_matches),
              formatValue(results.execution_time, 'time')
            ],
            backgroundColor: [
              'rgba(168, 85, 247, 0.5)',
              'rgba(34, 197, 94, 0.5)',
              'rgba(59, 130, 246, 0.5)'
            ],
            borderColor: [
              'rgba(168, 85, 247, 1)',
              'rgba(34, 197, 94, 1)',
              'rgba(59, 130, 246, 1)'
            ],
            borderWidth: 1
          }]
        };

      default:
        return null;
    }
  };

  const getOptimalityData = () => {
    const metrics = results.metrics || {};
    
    if (problem === 'tsp' && metrics.optimal_cost) {
      return {
        labels: ['Current Solution', 'Optimal Solution'],
        datasets: [{
          data: [
            formatValue(results.cost),
            formatValue(metrics.optimal_cost)
          ],
          backgroundColor: [
            'rgba(245, 158, 11, 0.5)',
            'rgba(34, 197, 94, 0.5)'
          ],
          borderColor: [
            'rgba(245, 158, 11, 1)',
            'rgba(34, 197, 94, 1)'
          ],
          borderWidth: 1
        }]
      };
    }
    
    if (problem === 'knapsack' && metrics.optimal_value) {
      return {
        labels: ['Current Solution', 'Optimal Solution'],
        datasets: [{
          data: [
            formatValue(results.total_value),
            formatValue(metrics.optimal_value)
          ],
          backgroundColor: [
            'rgba(245, 158, 11, 0.5)',
            'rgba(34, 197, 94, 0.5)'
          ],
          borderColor: [
            'rgba(245, 158, 11, 1)',
            'rgba(34, 197, 94, 1)'
          ],
          borderWidth: 1
        }]
      };
    }
    
    if (problem === 'matching' && metrics.optimal_weight) {
      return {
        labels: ['Current Solution', 'Optimal Solution'],
        datasets: [{
          data: [
            formatValue(results.total_weight),
            formatValue(metrics.optimal_weight)
          ],
          backgroundColor: [
            'rgba(245, 158, 11, 0.5)',
            'rgba(34, 197, 94, 0.5)'
          ],
          borderColor: [
            'rgba(245, 158, 11, 1)',
            'rgba(34, 197, 94, 1)'
          ],
          borderWidth: 1
        }]
      };
    }
    
    return null;
  };

  const performanceData = getPerformanceData();
  const optimalityData = getOptimalityData();

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: `${problem.toUpperCase()} Performance Metrics`
      },
    },
    scales: {
      y: {
        beginAtZero: true,
      },
    },
  };

  const doughnutOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
      },
      title: {
        display: true,
        text: 'Solution vs Optimal'
      },
    },
  };

  return (
    <div className="space-y-6">
      {/* Performance Metrics Chart */}
      {performanceData && (
        <div className="chart-container">
          <Bar data={performanceData} options={chartOptions} />
        </div>
      )}

      {/* Optimality Comparison Chart */}
      {optimalityData && (
        <div className="chart-container">
          <Doughnut data={optimalityData} options={doughnutOptions} />
        </div>
      )}

      {/* Execution Time Analysis */}
      <div className="chart-container">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center">
            <div className="text-2xl font-bold text-blue-600">
              {formatValue(results.execution_time, 'time').toFixed(2)} ms
            </div>
            <div className="text-sm text-gray-600">Execution Time</div>
          </div>
          
          {problem === 'tsp' && (
            <div className="text-center">
              <div className="text-2xl font-bold text-green-600">
                {results.solution?.length || 0}
              </div>
              <div className="text-sm text-gray-600">Cities Visited</div>
            </div>
          )}
          
          {problem === 'knapsack' && (
            <div className="text-center">
              <div className="text-2xl font-bold text-purple-600">
                {results.metrics?.num_items_selected || 0}
              </div>
              <div className="text-sm text-gray-600">Items Selected</div>
            </div>
          )}
          
          {problem === 'matching' && (
            <div className="text-center">
              <div className="text-2xl font-bold text-indigo-600">
                {results.metrics?.num_matches || 0}
              </div>
              <div className="text-sm text-gray-600">Matches Found</div>
            </div>
          )}
          
          {results.metrics?.optimality_gap !== undefined && (
            <div className="text-center">
              <div className={`text-2xl font-bold ${results.metrics.optimality_gap < 0.01 ? 'text-green-600' : 'text-yellow-600'}`}>
                {formatValue(results.metrics.optimality_gap, 'percentage').toFixed(2)}%
              </div>
              <div className="text-sm text-gray-600">Optimality Gap</div>
            </div>
          )}
        </div>
      </div>

      {/* Algorithm Efficiency Indicator */}
      <div className="chart-container">
        <h4 className="font-medium text-gray-900 mb-4">Algorithm Efficiency</h4>
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-sm text-gray-600">Speed</span>
            <div className="flex items-center">
              <div className="w-32 bg-gray-200 rounded-full h-2 mr-2">
                <div 
                  className="bg-green-500 h-2 rounded-full" 
                  style={{ 
                    width: `${Math.min(100, Math.max(0, 100 - (formatValue(results.execution_time, 'time') / 10)))}%` 
                  }}
                ></div>
              </div>
              <span className="text-xs text-gray-500">
                {formatValue(results.execution_time, 'time') < 100 ? 'Fast' : 
                 formatValue(results.execution_time, 'time') < 1000 ? 'Medium' : 'Slow'}
              </span>
            </div>
          </div>
          
          {results.metrics?.optimality_gap !== undefined && (
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-600">Quality</span>
              <div className="flex items-center">
                <div className="w-32 bg-gray-200 rounded-full h-2 mr-2">
                  <div 
                    className={`h-2 rounded-full ${
                      results.metrics.optimality_gap < 0.01 ? 'bg-green-500' :
                      results.metrics.optimality_gap < 0.1 ? 'bg-yellow-500' : 'bg-red-500'
                    }`}
                    style={{ 
                      width: `${Math.min(100, Math.max(0, 100 - (formatValue(results.metrics.optimality_gap, 'percentage') * 10)))}%` 
                    }}
                  ></div>
                </div>
                <span className="text-xs text-gray-500">
                  {results.metrics.optimality_gap < 0.01 ? 'Excellent' :
                   results.metrics.optimality_gap < 0.1 ? 'Good' : 'Fair'}
                </span>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Charts;
