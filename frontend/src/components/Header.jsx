import './Header.css';
import { FaShieldAlt } from 'react-icons/fa';

function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="header-main">
          <h1 className="title">
            <FaShieldAlt className="icon" />
            Sri Lankan NIC Validator
          </h1>
          <p className="subtitle">DFA-Based Automaton Implementation</p>
        </div>
      </div>
      <div className="header-decoration"></div>
    </header>
  );
}

export default Header;
