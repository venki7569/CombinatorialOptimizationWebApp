import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';

const GraphVisualizer = ({ problem, results, dataset }) => {
  const svgRef = useRef(null);

  useEffect(() => {
    if (!results || !dataset || problem !== 'tsp') return;

    const svg = d3.select(svgRef.current);
    svg.selectAll("*").remove(); // Clear previous visualization

    const width = 600;
    const height = 400;
    const margin = { top: 20, right: 20, bottom: 20, left: 20 };
    const innerWidth = width - margin.left - margin.right;
    const innerHeight = height - margin.top - margin.bottom;

    // Create main group
    const g = svg
      .attr("width", width)
      .attr("height", height)
      .append("g")
      .attr("transform", `translate(${margin.left},${margin.top})`);

    // Get coordinates
    const coordinates = dataset.coordinates || [];
    const solution = results.solution || [];

    if (coordinates.length === 0) {
      g.append("text")
        .attr("x", innerWidth / 2)
        .attr("y", innerHeight / 2)
        .attr("text-anchor", "middle")
        .attr("fill", "#666")
        .text("No coordinate data available");
      return;
    }

    // Create scales
    const xScale = d3.scaleLinear()
      .domain(d3.extent(coordinates, d => d[0]))
      .range([0, innerWidth]);

    const yScale = d3.scaleLinear()
      .domain(d3.extent(coordinates, d => d[1]))
      .range([innerHeight, 0]);

    // Draw cities
    const cities = g.selectAll(".city")
      .data(coordinates)
      .enter()
      .append("circle")
      .attr("class", "city")
      .attr("cx", d => xScale(d[0]))
      .attr("cy", d => yScale(d[1]))
      .attr("r", 6)
      .attr("fill", "#3b82f6")
      .attr("stroke", "#1e40af")
      .attr("stroke-width", 2);

    // Add city labels
    g.selectAll(".city-label")
      .data(coordinates)
      .enter()
      .append("text")
      .attr("class", "city-label")
      .attr("x", d => xScale(d[0]) + 10)
      .attr("y", d => yScale(d[1]) + 5)
      .attr("font-size", "12px")
      .attr("fill", "#374151")
      .text((d, i) => i);

    // Draw TSP path
    if (solution.length > 1) {
      const pathData = solution.map(i => coordinates[i]).filter(d => d);
      
      // Create line generator
      const line = d3.line()
        .x(d => xScale(d[0]))
        .y(d => yScale(d[1]))
        .curve(d3.curveLinear);

      // Draw path
      g.append("path")
        .datum(pathData)
        .attr("class", "tsp-path")
        .attr("d", line)
        .attr("fill", "none")
        .attr("stroke", "#ef4444")
        .attr("stroke-width", 2)
        .attr("stroke-dasharray", "5,5");

      // Add arrows to show direction
      const pathLength = g.select(".tsp-path").node().getTotalLength();
      const numArrows = Math.min(solution.length - 1, 10); // Limit number of arrows
      
      for (let i = 0; i < numArrows; i++) {
        const point = g.select(".tsp-path").node().getPointAtLength((pathLength / numArrows) * i);
        const nextPoint = g.select(".tsp-path").node().getPointAtLength((pathLength / numArrows) * (i + 0.5));
        
        const angle = Math.atan2(nextPoint.y - point.y, nextPoint.x - point.x);
        
        g.append("path")
          .attr("d", `M ${point.x} ${point.y} L ${point.x - 8 * Math.cos(angle - Math.PI / 6)} ${point.y - 8 * Math.sin(angle - Math.PI / 6)} L ${point.x - 8 * Math.cos(angle + Math.PI / 6)} ${point.y - 8 * Math.sin(angle + Math.PI / 6)} Z`)
          .attr("fill", "#ef4444")
          .attr("opacity", 0.8);
      }
    }

    // Add title
    g.append("text")
      .attr("x", innerWidth / 2)
      .attr("y", -5)
      .attr("text-anchor", "middle")
      .attr("font-size", "14px")
      .attr("font-weight", "bold")
      .attr("fill", "#374151")
      .text(`TSP Solution - Total Distance: ${results.cost?.toFixed(2) || 'N/A'}`);

  }, [problem, results, dataset]);

  if (problem !== 'tsp') {
    return (
      <div className="text-center py-8 text-gray-500">
        <p>Graph visualization is only available for TSP problems</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="bg-white border border-gray-200 rounded-lg p-4">
        <svg ref={svgRef} className="w-full"></svg>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
        <div className="bg-blue-50 rounded-lg p-3">
          <h4 className="font-medium text-blue-900 mb-2">Legend</h4>
          <div className="space-y-1 text-blue-700">
            <div className="flex items-center">
              <div className="w-4 h-4 bg-blue-500 rounded-full mr-2"></div>
              <span>Cities</span>
            </div>
            <div className="flex items-center">
              <div className="w-4 h-0.5 bg-red-500 mr-2" style={{borderTop: '2px dashed #ef4444'}}></div>
              <span>TSP Path</span>
            </div>
            <div className="flex items-center">
              <div className="w-0 h-0 mr-2" style={{borderLeft: '4px solid transparent', borderRight: '4px solid transparent', borderBottom: '6px solid #ef4444'}}></div>
              <span>Direction</span>
            </div>
          </div>
        </div>
        
        <div className="bg-green-50 rounded-lg p-3">
          <h4 className="font-medium text-green-900 mb-2">Solution Info</h4>
          <div className="space-y-1 text-green-700">
            <p><strong>Path:</strong> {results.solution?.join(' → ') || 'N/A'}</p>
            <p><strong>Distance:</strong> {results.cost?.toFixed(2) || 'N/A'}</p>
            <p><strong>Cities:</strong> {results.solution?.length - 1 || 0}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default GraphVisualizer;
