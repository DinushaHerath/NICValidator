import { FaBook, FaCheckCircle } from 'react-icons/fa';
import './Footer.css';

function Footer() {
  return (
    <footer className="footer">
      <div className="footer-content">
        <div className="footer-section">
          <h3><FaBook /> Automata Theory Assignment</h3>
          <p>DFA-based Sri Lankan NIC Number Validator</p>
          <p className="date">December 2025</p>
        </div>
        
        <div className="footer-section">
          <h4>Components</h4>
          <ul>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> DFA Implementation</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> Flask REST API</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> React Frontend</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> Comprehensive Testing</li>
          </ul>
        </div>

        <div className="footer-section">
          <h4>Features</h4>
          <ul>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> Old & New Format Support</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> Real-time Validation</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> State Visualization</li>
            <li><FaCheckCircle style={{marginRight: '8px', color: 'var(--success)'}} /> Information Extraction</li>
          </ul>
        </div>
      </div>
      
      <div className="footer-bottom">
        <p>© 2025 - Sri Lankan NIC Validator | Dinusha Herath</p>
      </div>
    </footer>
  );
}

export default Footer;
