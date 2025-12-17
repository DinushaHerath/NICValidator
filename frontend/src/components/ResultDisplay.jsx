import { FaCheckCircle, FaTimesCircle, FaInfoCircle, FaUser, FaBirthdayCake, FaCalendarAlt, FaClock, FaMale, FaFemale, FaCalendarDay, FaHashtag, FaExclamationTriangle, FaExchangeAlt, FaSpinner } from 'react-icons/fa';
import './ResultDisplay.css';

function ResultDisplay({ result, loading }) {
  if (loading) {
    return (
      <div className="result-card">
        <div className="loading">
          <FaSpinner className="spinner" style={{fontSize: '50px', color: 'var(--primary)'}} />
          <p>Validating NIC...</p>
        </div>
      </div>
    );
  }

  if (!result) return null;

  const { accepted, final_state, state_history, format, error, info } = result;

  return (
    <div className={`result-card ${accepted ? 'accepted' : 'rejected'}`}>
      {/* Status Header */}
      <div className="result-header">
        {accepted ? (
          <div className="status success">
            <FaCheckCircle className="status-icon" />
            <span className="status-text">ACCEPTED</span>
          </div>
        ) : (
          <div className="status failure">
            <FaTimesCircle className="status-icon" />
            <span className="status-text">REJECTED</span>
          </div>
        )}
      </div>

      {/* Main Result */}
      <div className="result-body">
        {accepted ? (
          <>
            <div className="result-section">
              <h3><FaInfoCircle /> Validation Details</h3>
              <div className="detail-grid">
                <div className="detail-item">
                  <span className="detail-label">Format:</span>
                  <span className="detail-value format-badge">{format}</span>
                </div>
                <div className="detail-item">
                  <span className="detail-label">Final State:</span>
                  <span className="detail-value state-badge">{final_state}</span>
                </div>
              </div>
            </div>

            {info && (
              <div className="result-section">
                <h3><FaUser /> Extracted Information</h3>
                <div className="info-grid">
                  <div className="info-card">
                    <FaBirthdayCake className="info-icon" />
                    <div className="info-content">
                      <div className="info-label">Year of Birth</div>
                      <div className="info-value">{info.year_of_birth}</div>
                    </div>
                  </div>

                  <div className="info-card">
                    <FaCalendarAlt className="info-icon" />
                    <div className="info-content">
                      <div className="info-label">Birth Date</div>
                      <div className="info-value">{info.birth_date}</div>
                    </div>
                  </div>

                  <div className="info-card">
                    <FaClock className="info-icon" />
                    <div className="info-content">
                      <div className="info-label">Age</div>
                      <div className="info-value">{info.age} years</div>
                    </div>
                  </div>

                  <div className="info-card">
                    {info.gender === 'Male' ? <FaMale className="info-icon" /> : <FaFemale className="info-icon" />}
                    <div className="info-content">
                      <div className="info-label">Gender</div>
                      <div className="info-value">{info.gender}</div>
                    </div>
                  </div>

                  <div className="info-card">
                    <FaCalendarDay className="info-icon" />
                    <div className="info-content">
                      <div className="info-label">Day of Year</div>
                      <div className="info-value">
                        {info.day_of_year}
                        {info.original_day_of_year !== info.day_of_year && 
                          <span className="info-note"> (orig: {info.original_day_of_year})</span>
                        }
                      </div>
                    </div>
                  </div>

                  <div className="info-card">
                    <FaHashtag className="info-icon" />
                    <div className="info-content">
                      <div className="info-label">Serial Number</div>
                      <div className="info-value">{info.serial_number}</div>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </>
        ) : (
          <div className="result-section">
            <h3><FaExclamationTriangle /> Error Details</h3>
            <div className="error-box">
              <p>{error}</p>
              <p className="error-state">Final State: {final_state}</p>
            </div>
          </div>
        )}

        {/* State Transitions */}
        <div className="result-section">
          <h3><FaExchangeAlt /> State Transitions</h3>
          <div className="state-flow">
            {state_history.map((state, index) => (
              <span key={index} className="state-flow-item">
                <span className={`state-node ${state.includes('accept') ? 'accept' : state === 'q_reject' ? 'reject' : ''}`}>
                  {state}
                </span>
                {index < state_history.length - 1 && (
                  <span className="state-arrow">→</span>
                )}
              </span>
            ))}
          </div>
          <div className="state-count">
            Total transitions: {state_history.length - 1}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ResultDisplay;
