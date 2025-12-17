import { useState, useEffect } from 'react';
import { FaSearch, FaChartBar, FaBook, FaLightbulb, FaCheckSquare } from 'react-icons/fa';
import Header from './components/Header';
import ValidatorForm from './components/ValidatorForm';
import ResultDisplay from './components/ResultDisplay';
import StateVisualization from './components/StateVisualization';
import DFADefinition from './components/DFADefinition';
import ExamplesSection from './components/ExamplesSection';
import TestResults from './components/TestResults';
import Footer from './components/Footer';
import './App.css';

function App() {
  const [validationResult, setValidationResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('validator');

  const handleValidation = (result) => {
    setValidationResult(result);
  };

  const handleLoading = (isLoading) => {
    setLoading(isLoading);
  };

  return (
    <div className="app">
      <Header />
      
      <main className="main-content">
        <div className="container">
          {/* Tab Navigation */}
          <div className="tabs">
            <button
              className={`tab ${activeTab === 'validator' ? 'active' : ''}`}
              onClick={() => setActiveTab('validator')}
            >
              <FaSearch /> Validator
            </button>
            <button
              className={`tab ${activeTab === 'visualization' ? 'active' : ''}`}
              onClick={() => setActiveTab('visualization')}
            >
              <FaChartBar /> Visualization
            </button>
            <button
              className={`tab ${activeTab === 'dfa' ? 'active' : ''}`}
              onClick={() => setActiveTab('dfa')}
            >
              <FaBook /> DFA Definition
            </button>
            <button
              className={`tab ${activeTab === 'examples' ? 'active' : ''}`}
              onClick={() => setActiveTab('examples')}
            >
              <FaLightbulb /> Examples
            </button>
            <button
              className={`tab ${activeTab === 'tests' ? 'active' : ''}`}
              onClick={() => setActiveTab('tests')}
            >
              <FaCheckSquare /> Tests
            </button>
          </div>

          {/* Tab Content */}
          <div className="tab-content">
            {activeTab === 'validator' && (
              <div className="validator-section">
                <ValidatorForm
                  onValidate={handleValidation}
                  onLoading={handleLoading}
                />
                {validationResult && (
                  <ResultDisplay result={validationResult} loading={loading} />
                )}
              </div>
            )}

            {activeTab === 'visualization' && (
              <StateVisualization validationResult={validationResult} />
            )}

            {activeTab === 'dfa' && <DFADefinition />}

            {activeTab === 'examples' && (
              <ExamplesSection onExampleSelect={handleValidation} />
            )}

            {activeTab === 'tests' && <TestResults />}
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}

export default App;
