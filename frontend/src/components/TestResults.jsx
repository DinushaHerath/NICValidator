import { useState, useEffect } from 'react';
import { runTests } from '../api';
import { FaCheckSquare, FaRocket, FaSyncAlt, FaCheckCircle, FaTimesCircle, FaSpinner } from 'react-icons/fa';
import './TestResults.css';

function TestResults() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleRunTests = async () => {
    setLoading(true);
    try {
      const data = await runTests();
      setResults(data);
    } catch (error) {
      console.error('Error running tests:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="test-container">
      <div className="test-card">
        <h2><FaCheckSquare /> Test Suite</h2>
        <p className="test-description">
          Run comprehensive test suite with {results ? results.total : '20+'} test cases
        </p>

        {!results && !loading && (
          <button onClick={handleRunTests} className="run-tests-btn">
            <FaRocket /> Run All Tests
          </button>
        )}

        {loading && (
          <div className="loading">
            <FaSpinner className="spinner" style={{fontSize: '50px', color: 'var(--primary)'}} />
            <p>Running tests...</p>
          </div>
        )}

        {results && (
          <div className="test-results">
            <div className="test-summary">
              <div className="summary-stat">
                <div className="stat-number">{results.total}</div>
                <div className="stat-label">Total Tests</div>
              </div>
              <div className="summary-stat success">
                <div className="stat-number">{results.passed}</div>
                <div className="stat-label">Passed</div>
              </div>
              <div className="summary-stat failure">
                <div className="stat-number">{results.failed}</div>
                <div className="stat-label">Failed</div>
              </div>
              <div className="summary-stat">
                <div className="stat-number">
                  {((results.passed / results.total) * 100).toFixed(1)}%
                </div>
                <div className="stat-label">Success Rate</div>
              </div>
            </div>

            <div className="test-actions">
              <button onClick={handleRunTests} className="rerun-btn">
                <FaSyncAlt /> Re-run Tests
              </button>
            </div>

            <div className="test-list">
              <h3>Test Results</h3>
              {results.test_results.map((test, index) => (
                <div
                  key={index}
                  className={`test-item ${test.passed ? 'passed' : 'failed'}`}
                >
                  <div className="test-header">
                    <span className="test-status">
                      {test.passed ? <FaCheckCircle /> : <FaTimesCircle />}
                    </span>
                    <span className="test-nic">{test.nic}</span>
                  </div>
                  <div className="test-description">{test.description}</div>
                  {!test.passed && (
                    <div className="test-error">
                      <strong>Expected:</strong> {test.expected ? 'Valid' : 'Invalid'} | 
                      <strong> Got:</strong> {test.actual ? 'Valid' : 'Invalid'}
                      {test.result.error && (
                        <div className="error-detail">{test.result.error}</div>
                      )}
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default TestResults;
