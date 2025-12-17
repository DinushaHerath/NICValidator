import { useState, useEffect } from 'react';
import { getExamples, validateNIC } from '../api';
import { FaLightbulb, FaCheckCircle, FaTimesCircle, FaSpinner } from 'react-icons/fa';
import './ExamplesSection.css';

function ExamplesSection({ onExampleSelect }) {
  const [examples, setExamples] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadExamples();
  }, []);

  const loadExamples = async () => {
    try {
      const data = await getExamples();
      setExamples(data.examples || []);
    } catch (error) {
      console.error('Error loading examples:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleExampleClick = async (nic) => {
    try {
      const result = await validateNIC(nic);
      onExampleSelect(result);
    } catch (error) {
      console.error('Error validating example:', error);
    }
  };

  if (loading) {
    return (
      <div className="examples-container">
        <div className="loading">
          <FaSpinner className="spinner" style={{fontSize: '50px', color: 'var(--primary)'}} />
          <p>Loading examples...</p>
        </div>
      </div>
    );
  }

  const validExamples = examples.filter(ex => ex.valid);
  const invalidExamples = examples.filter(ex => !ex.valid);

  return (
    <div className="examples-container">
      <div className="examples-card">
        <h2><FaLightbulb /> Example NIC Numbers</h2>
        <p className="examples-description">
          Click on any example to automatically validate it
        </p>

        <div className="examples-section">
          <h3 className="section-title valid-title"><FaCheckCircle /> Valid Examples</h3>
          <div className="examples-grid">
            {validExamples.map((example, index) => (
              <div
                key={index}
                className="example-item valid"
                onClick={() => handleExampleClick(example.nic)}
              >
                <div className="example-nic">{example.nic}</div>
                <div className="example-desc">{example.description}</div>
                <div className="example-action">Click to validate →</div>
              </div>
            ))}
          </div>
        </div>

        <div className="examples-section">
          <h3 className="section-title invalid-title"><FaTimesCircle /> Invalid Examples</h3>
          <div className="examples-grid">
            {invalidExamples.map((example, index) => (
              <div
                key={index}
                className="example-item invalid"
                onClick={() => handleExampleClick(example.nic)}
              >
                <div className="example-nic">{example.nic}</div>
                <div className="example-desc">{example.description}</div>
                <div className="example-action">Click to validate →</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ExamplesSection;
