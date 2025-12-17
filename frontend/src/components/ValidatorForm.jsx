import { useState } from 'react';
import { validateNIC } from '../api';
import { FaSearch, FaCheckCircle, FaTimesCircle, FaInfoCircle } from 'react-icons/fa';
import './ValidatorForm.css';

function ValidatorForm({ onValidate, onLoading }) {
  const [nic, setNic] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    if (!nic.trim()) {
      setError('Please enter a NIC number');
      return;
    }

    onLoading(true);
    
    try {
      const result = await validateNIC(nic);
      onValidate(result);
    } catch (err) {
      setError(err.message || 'Failed to validate NIC');
      console.error('Validation error:', err);
    } finally {
      onLoading(false);
    }
  };

  const handleClear = () => {
    setNic('');
    setError('');
    onValidate(null);
  };

  const quickFillExample = (exampleNIC) => {
    setNic(exampleNIC);
    setError('');
  };

  return (
    <div className="validator-form-container">
      <div className="form-card">
        <div className="form-header">
          <h2><FaSearch style={{marginRight: '10px'}} /> Validate NIC Number</h2>
          <p>Enter a Sri Lankan National Identity Card number to validate</p>
        </div>

        <form onSubmit={handleSubmit} className="form">
          <div className="input-group">
            <label htmlFor="nic-input" className="label">
              NIC Number
            </label>
            <input
              id="nic-input"
              type="text"
              value={nic}
              onChange={(e) => setNic(e.target.value.toUpperCase())}
              placeholder="e.g., 993451234V or 199934512345"
              className={`input ${error ? 'error' : ''}`}
              maxLength="12"
            />
            {error && <span className="error-message">{error}</span>}
          </div>

          <div className="button-group">
            <button type="submit" className="btn btn-primary">
              <FaCheckCircle /> Validate
            </button>
            <button type="button" onClick={handleClear} className="btn btn-secondary">
              <FaTimesCircle /> Clear
            </button>
          </div>
        </form>

        <div className="quick-fill">
          <p className="quick-fill-label">Quick Fill Examples:</p>
          <div className="quick-fill-buttons">
            <button
              type="button"
              onClick={() => quickFillExample('993451234V')}
              className="quick-btn"
            >
              993451234V
            </button>
            <button
              type="button"
              onClick={() => quickFillExample('199934512345')}
              className="quick-btn"
            >
              199934512345
            </button>
            <button
              type="button"
              onClick={() => quickFillExample('856231234V')}
              className="quick-btn"
            >
              856231234V
            </button>
          </div>
        </div>

        <div className="format-info">
          <div className="format-box">
            <h4><FaInfoCircle /> Old Format (10 chars)</h4>
            <p><strong>YY DDD SSSS V/X</strong></p>
            <ul>
              <li>YY: Year (last 2 digits)</li>
              <li>DDD: Day of year (+500 for females)</li>
              <li>SSSS: Serial number</li>
              <li>V/X: Suffix</li>
            </ul>
          </div>

          <div className="format-box">
            <h4><FaInfoCircle /> New Format (12 digits)</h4>
            <p><strong>YYYY DDD SSSSS</strong></p>
            <ul>
              <li>YYYY: Year (4 digits)</li>
              <li>DDD: Day of year (+500 for females)</li>
              <li>SSSSS: Serial number</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ValidatorForm;
