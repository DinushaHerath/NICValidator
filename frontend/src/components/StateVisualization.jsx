import { useState, useEffect } from 'react';
import { getVisualizationDiagram, getStepByStep } from '../api';
import { FaProjectDiagram, FaSpinner } from 'react-icons/fa';
import './StateVisualization.css';

function StateVisualization({ validationResult }) {
  const [diagram, setDiagram] = useState(null);
  const [steps, setSteps] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDiagram();
  }, []);

  useEffect(() => {
    if (validationResult && validationResult.nic) {
      loadSteps(validationResult.processed_nic);
    }
  }, [validationResult]);

  const loadDiagram = async () => {
    try {
      const data = await getVisualizationDiagram();
      setDiagram(data);
    } catch (error) {
      console.error('Error loading diagram:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadSteps = async (nic) => {
    try {
      const data = await getStepByStep(nic);
      setSteps(data);
    } catch (error) {
      console.error('Error loading steps:', error);
    }
  };

  if (loading) {
    return (
      <div className="visualization-container">
        <div className="loading">
          <FaSpinner className="spinner" style={{fontSize: '50px', color: 'var(--primary)'}} />
          <p>Loading visualization...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="visualization-container">
      <div className="viz-card">
        <h2><FaProjectDiagram /> DFA State Diagram</h2>
        <p className="viz-description">
          Visual representation of the Deterministic Finite Automaton
        </p>

        {diagram && (
          <div className="diagram-info">
            <div className="diagram-stats">
              <div className="stat">
                <span className="stat-label">States:</span>
                <span className="stat-value">{diagram.nodes.length}</span>
              </div>
              <div className="stat">
                <span className="stat-label">Transitions:</span>
                <span className="stat-value">{diagram.edges.length}</span>
              </div>
              <div className="stat">
                <span className="stat-label">Accept States:</span>
                <span className="stat-value">{diagram.accept_states.length}</span>
              </div>
            </div>

            <div className="legend">
              <h3>Legend</h3>
              <div className="legend-items">
                <div className="legend-item">
                  <div className="legend-box start"></div>
                  <span>Start State</span>
                </div>
                <div className="legend-item">
                  <div className="legend-box normal"></div>
                  <span>Normal State</span>
                </div>
                <div className="legend-item">
                  <div className="legend-box branch"></div>
                  <span>Branch State</span>
                </div>
                <div className="legend-item">
                  <div className="legend-box accept"></div>
                  <span>Accept State</span>
                </div>
                <div className="legend-item">
                  <div className="legend-box reject"></div>
                  <span>Reject State</span>
                </div>
              </div>
            </div>

            <div className="diagram-description">
              <h3>How It Works</h3>
              <ul>
                <li><strong>Linear Path (q0 → q9):</strong> Processes first 9 digits</li>
                <li><strong>Branching at q9:</strong> Determines old vs new format</li>
                <li><strong>Old Format Path:</strong> q9 + V/X → Accept</li>
                <li><strong>New Format Path:</strong> q9 → q10 → q11 → Accept</li>
              </ul>
            </div>
          </div>
        )}

        {steps && steps.steps && (
          <div className="steps-section">
            <h3>🔄 Step-by-Step Execution for: {steps.nic}</h3>
            <div className="steps-table">
              <table>
                <thead>
                  <tr>
                    <th>Step</th>
                    <th>State</th>
                    <th>Input</th>
                    <th>Description</th>
                  </tr>
                </thead>
                <tbody>
                  {steps.steps.map((step, index) => (
                    <tr key={index} className={index === steps.steps.length - 1 ? 'final-step' : ''}>
                      <td>{step.step}</td>
                      <td><code>{step.state}</code></td>
                      <td><code>{step.char}</code></td>
                      <td>{step.description}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default StateVisualization;
