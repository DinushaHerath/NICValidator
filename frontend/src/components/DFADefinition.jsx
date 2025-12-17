import { useState, useEffect } from 'react';
import { getDFADefinition } from '../api';
import { FaBook, FaSpinner } from 'react-icons/fa';
import './DFADefinition.css';

function DFADefinition() {
  const [dfa, setDfa] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDFA();
  }, []);

  const loadDFA = async () => {
    try {
      const data = await getDFADefinition();
      setDfa(data);
    } catch (error) {
      console.error('Error loading DFA:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="dfa-container">
        <div className="loading">
          <FaSpinner className="spinner" style={{fontSize: '50px', color: 'var(--primary)'}} />
          <p>Loading DFA definition...</p>
        </div>
      </div>
    );
  }

  if (!dfa) {
    return <div className="dfa-container"><p>Failed to load DFA definition</p></div>;
  }

  return (
    <div className="dfa-container">
      <div className="dfa-card">
        <h2><FaBook /> Formal DFA Definition</h2>
        <p className="dfa-description">
          Complete formal specification of the Deterministic Finite Automaton
        </p>

        {/* Formal Components */}
        <div className="formal-section">
          <h3>1. Set of States (Q)</h3>
          <div className="states-grid">
            {dfa.states.map((state) => (
              <div key={state} className={`state-chip ${state.includes('accept') ? 'accept' : state === 'q_reject' ? 'reject' : state === 'q0' ? 'start' : ''}`}>
                {state}
              </div>
            ))}
          </div>
          <p className="count-info">Total states: {dfa.states.length}</p>
        </div>

        <div className="formal-section">
          <h3>2. Alphabet (Σ)</h3>
          <div className="alphabet-display">
            <code>{'{'}  {dfa.alphabet.join(', ')}  {'}'}</code>
          </div>
          <p className="info-text">
            • 0-9: Digit characters for NIC number<br/>
            • V, X: Suffix characters for old format
          </p>
        </div>

        <div className="formal-section">
          <h3>3. Start State (q₀)</h3>
          <div className="start-state">
            <span className="state-chip start">{dfa.start_state}</span>
          </div>
          <p className="info-text">Initial state where processing begins</p>
        </div>

        <div className="formal-section">
          <h3>4. Accept States (F)</h3>
          <div className="accept-states">
            {dfa.accept_states.map((state) => (
              <span key={state} className="state-chip accept">
                {state}
              </span>
            ))}
          </div>
          <p className="info-text">
            • q_accept_old: Accepts old format (10 chars)<br/>
            • q_accept_new: Accepts new format (12 digits)
          </p>
        </div>

        <div className="formal-section">
          <h3>5. Transition Function (δ)</h3>
          <div className="transition-table">
            <table>
              <thead>
                <tr>
                  <th>Current State</th>
                  <th>Input Symbol</th>
                  <th>Next State</th>
                </tr>
              </thead>
              <tbody>
                {Object.entries(dfa.transition_table).map(([state, transitions]) =>
                  Object.entries(transitions).map(([symbol, nextState], index) => (
                    <tr key={`${state}-${symbol}`}>
                      <td><code>{state}</code></td>
                      <td><code>{symbol === 'digit' ? '0-9' : symbol}</code></td>
                      <td><code>{nextState}</code></td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        </div>

        {/* State Descriptions */}
        <div className="formal-section">
          <h3>State Descriptions</h3>
          <div className="state-descriptions">
            {Object.entries(dfa.state_descriptions).map(([state, description]) => (
              <div key={state} className="description-item">
                <span className="desc-state"><code>{state}</code></span>
                <span className="desc-text">{description}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Formal Notation */}
        <div className="formal-section notation-section">
          <h3>Formal Notation</h3>
          <div className="notation-box">
            <p><strong>M = (Q, Σ, δ, q₀, F)</strong></p>
            <p className="notation-detail">Where:</p>
            <ul>
              <li><strong>Q</strong> = Set of {dfa.states.length} states</li>
              <li><strong>Σ</strong> = Alphabet of {dfa.alphabet.length} symbols</li>
              <li><strong>δ</strong> = Transition function Q × Σ → Q</li>
              <li><strong>q₀</strong> = Start state ({dfa.start_state})</li>
              <li><strong>F</strong> = Set of {dfa.accept_states.length} accept states</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DFADefinition;
