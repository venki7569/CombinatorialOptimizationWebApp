# Combinatorial Optimization Web Application

A comprehensive web application for solving and visualizing combinatorial optimization problems including Traveling Salesman Problem (TSP), Knapsack Problem, and Maximum Weight Matching.

## 🚀 Features

### Problems Supported
- **Traveling Salesman Problem (TSP)**: Find the shortest route visiting all cities exactly once
- **Knapsack Problem**: Maximize value while respecting weight constraints
- **Maximum Weight Matching**: Find maximum weight matching in a graph

### Algorithms Implemented
- **Greedy Algorithms**: Fast heuristics for quick solutions
- **Dynamic Programming**: Exact solutions for smaller instances
- **Hybrid Approaches**: Combining multiple strategies for better results

### Visualization & Analysis
- Interactive graph visualization for TSP solutions
- Performance metrics and charts
- Algorithm comparison tools
- Real-time execution time tracking

## 🏗️ Architecture

```
CombinatorialOptimizationWebApp/
├── backend/                      # FastAPI Python backend
│   ├── app.py                    # Main FastAPI application
│   ├── routes/                   # API route handlers
│   │   ├── tsp_routes.py
│   │   ├── knapsack_routes.py
│   │   └── matching_routes.py
│   ├── algorithms/               # Algorithm implementations
│   │   ├── greedy/              # Greedy algorithms
│   │   ├── dp/                  # Dynamic programming
│   │   ├── backtracking/        # Backtracking algorithms
│   │   └── branch_bound/        # Branch and bound
│   ├── utils/                   # Utility modules
│   │   ├── metrics.py           # Performance metrics
│   │   ├── dataset_loader.py    # Dataset management
│   │   └── timer.py             # Execution timing
│   └── requirements.txt
├── frontend/                     # React SPA frontend
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── AlgorithmSelector.jsx
│   │   │   ├── DatasetUploader.jsx
│   │   │   ├── ResultsTable.jsx
│   │   │   ├── GraphVisualizer.jsx
│   │   │   └── Charts.jsx
│   │   ├── services/            # API communication
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.js
│   └── package.json
├── data/                         # Sample datasets
│   ├── tsp/
│   ├── knapsack/
│   └── matching/
└── results/                      # Experiment results
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend server:**
   ```bash
   python app.py
   ```
   
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```
   
   The application will be available at `http://localhost:3000`

## 📊 Usage

### 1. Select Problem Type
Choose from TSP, Knapsack, or Matching problems using the dropdown in the header.

### 2. Choose Algorithm
Select an algorithm from the available methods:
- **TSP**: Greedy, 2-opt, Closest Insertion, Held-Karp DP
- **Knapsack**: Greedy by value/density/weight, DP, Fractional
- **Matching**: Greedy by weight/cardinality, Random, Hybrid

### 3. Load Dataset
- Use existing sample datasets
- Create new sample datasets with custom parameters
- Upload your own datasets (JSON/CSV format)

### 4. Run Experiment
Click "Run Experiment" to execute the selected algorithm on the chosen dataset.

### 5. Analyze Results
View detailed results including:
- Solution details and metrics
- Performance charts and visualizations
- Graph visualization (for TSP)
- Algorithm efficiency indicators

## 🔧 API Endpoints

### TSP Endpoints
- `GET /tsp/datasets` - List available TSP datasets
- `GET /tsp/datasets/{filename}` - Load specific dataset
- `POST /tsp/solve` - Solve TSP with specified algorithm
- `GET /tsp/methods` - List available TSP algorithms

### Knapsack Endpoints
- `GET /knapsack/datasets` - List available Knapsack datasets
- `GET /knapsack/datasets/{filename}` - Load specific dataset
- `POST /knapsack/solve` - Solve Knapsack with specified algorithm
- `POST /knapsack/solve_multiple` - Solve multiple capacity problems
- `GET /knapsack/methods` - List available Knapsack algorithms

### Matching Endpoints
- `GET /matching/datasets` - List available Matching datasets
- `GET /matching/datasets/{filename}` - Load specific dataset
- `POST /matching/solve` - Solve Matching with specified algorithm
- `GET /matching/methods` - List available Matching algorithms

## 📁 Dataset Formats

### TSP Dataset Format
```json
{
  "cities": ["City1", "City2", "City3"],
  "coordinates": [[0, 0], [10, 0], [5, 10]],
  "distance_matrix": [[0, 10, 11.18], [10, 0, 11.18], [11.18, 11.18, 0]],
  "name": "Sample TSP",
  "optimal_cost": 20.36
}
```

### Knapsack Dataset Format
```json
{
  "items": ["Item1", "Item2", "Item3"],
  "values": [60, 100, 120],
  "weights": [10, 20, 30],
  "capacity": 50,
  "name": "Sample Knapsack",
  "optimal_value": 220
}
```

### Matching Dataset Format
```json
{
  "weights": [[0, 10, 15], [10, 0, 25], [15, 25, 0]],
  "num_vertices": 3,
  "name": "Sample Matching",
  "optimal_weight": 35
}
```

## 🧪 Algorithm Details

### TSP Algorithms
- **Greedy**: Nearest neighbor heuristic - O(n²)
- **2-opt**: Greedy with local improvement - O(n²)
- **Closest Insertion**: Insertion heuristic - O(n²)
- **Held-Karp DP**: Exact solution - O(n²2ⁿ) (≤20 cities)

### Knapsack Algorithms
- **Greedy by Value**: Select highest value items - O(n log n)
- **Greedy by Density**: Select by value/weight ratio - O(n log n)
- **DP**: Exact solution - O(nW)
- **Fractional**: Optimal for fractional knapsack - O(n log n)

### Matching Algorithms
- **Greedy by Weight**: Select highest weight edges - O(E log E)
- **Greedy by Cardinality**: Maximum cardinality matching - O(E log E)
- **Random Greedy**: Random edge selection - O(E)

## 📈 Performance Metrics

The application tracks various performance metrics:
- **Execution Time**: Algorithm runtime in milliseconds
- **Solution Quality**: Cost/value/weight of found solution
- **Optimality Gap**: Difference from known optimal solution
- **Memory Usage**: Algorithm memory consumption
- **Feasibility**: Whether solution respects constraints

## 🎨 Visualization Features

- **TSP Path Visualization**: Interactive graph showing city connections and optimal route
- **Performance Charts**: Bar charts and doughnut charts for metrics comparison
- **Algorithm Efficiency**: Visual indicators for speed and quality
- **Real-time Updates**: Live updates during algorithm execution

## 🔍 Development

### Adding New Algorithms
1. Implement algorithm in appropriate directory under `backend/algorithms/`
2. Add route handler in `backend/routes/`
3. Update frontend method list in `frontend/src/components/AlgorithmSelector.jsx`

### Adding New Problem Types
1. Create new route file in `backend/routes/`
2. Implement algorithms in `backend/algorithms/`
3. Add frontend components for the new problem type
4. Update main App.jsx to include new problem

### Customizing UI
- Modify components in `frontend/src/components/`
- Update styling in `frontend/src/index.css`
- Configure Tailwind CSS in `frontend/tailwind.config.js`

## 🐛 Troubleshooting

### Common Issues

1. **Backend not starting:**
   - Check Python version (3.8+ required)
   - Verify all dependencies installed
   - Check port 8000 is available

2. **Frontend not connecting to backend:**
   - Ensure backend is running on port 8000
   - Check CORS settings in backend
   - Verify API_BASE URL in frontend

3. **Algorithm timeout:**
   - Reduce dataset size for large instances
   - Use faster algorithms for large problems
   - Check algorithm complexity limits

### Performance Tips
- Use greedy algorithms for large instances
- DP algorithms work best for small-medium problems
- Enable optimal cost comparison for better analysis

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For support and questions, please open an issue in the repository.

---

**Built with ❤️ using FastAPI, React, and D3.js**
