"""
DFA Visualization Generator
Automata Theory Make-Up Assignment

Generates visualization data for the DFA state diagram.

Author: Automata Theory Student
Date: December 2025
"""

from typing import Dict, List, Tuple


def generate_state_diagram_data() -> Dict:
    """
    Generate data structure for visualizing DFA state diagram
    
    Returns:
        Dictionary with nodes and edges for visualization
    """
    
    # Define node positions for clean layout
    nodes = [
        # Start and initial states
        {'id': 'q0', 'label': 'q0\nStart', 'x': 100, 'y': 300, 'type': 'start'},
        
        # Digit processing states (linear path)
        {'id': 'q1', 'label': 'q1\n1st digit', 'x': 200, 'y': 300, 'type': 'normal'},
        {'id': 'q2', 'label': 'q2\n2nd digit', 'x': 300, 'y': 300, 'type': 'normal'},
        {'id': 'q3', 'label': 'q3\n3rd digit', 'x': 400, 'y': 300, 'type': 'normal'},
        {'id': 'q4', 'label': 'q4\n4th digit', 'x': 500, 'y': 300, 'type': 'normal'},
        {'id': 'q5', 'label': 'q5\n5th digit', 'x': 600, 'y': 300, 'type': 'normal'},
        {'id': 'q6', 'label': 'q6\n6th digit', 'x': 700, 'y': 300, 'type': 'normal'},
        {'id': 'q7', 'label': 'q7\n7th digit', 'x': 800, 'y': 300, 'type': 'normal'},
        {'id': 'q8', 'label': 'q8\n8th digit', 'x': 900, 'y': 300, 'type': 'normal'},
        
        # Critical branching point
        {'id': 'q9', 'label': 'q9\n9th digit\n(Branch)', 'x': 1000, 'y': 300, 'type': 'branch'},
        
        # New format path
        {'id': 'q10', 'label': 'q10\n10th digit', 'x': 1100, 'y': 200, 'type': 'normal'},
        {'id': 'q11', 'label': 'q11\n11th digit', 'x': 1200, 'y': 200, 'type': 'normal'},
        {'id': 'q_accept_new', 'label': 'Accept\nNew Format', 'x': 1300, 'y': 200, 'type': 'accept'},
        
        # Old format path
        {'id': 'q_accept_old', 'label': 'Accept\nOld Format', 'x': 1100, 'y': 400, 'type': 'accept'},
        
        # Reject state
        {'id': 'q_reject', 'label': 'Reject', 'x': 700, 'y': 500, 'type': 'reject'},
    ]
    
    # Define edges (transitions)
    edges = [
        # Main digit path (q0 to q9)
        {'from': 'q0', 'to': 'q1', 'label': '0-9', 'type': 'digit'},
        {'from': 'q1', 'to': 'q2', 'label': '0-9', 'type': 'digit'},
        {'from': 'q2', 'to': 'q3', 'label': '0-9', 'type': 'digit'},
        {'from': 'q3', 'to': 'q4', 'label': '0-9', 'type': 'digit'},
        {'from': 'q4', 'to': 'q5', 'label': '0-9', 'type': 'digit'},
        {'from': 'q5', 'to': 'q6', 'label': '0-9', 'type': 'digit'},
        {'from': 'q6', 'to': 'q7', 'label': '0-9', 'type': 'digit'},
        {'from': 'q7', 'to': 'q8', 'label': '0-9', 'type': 'digit'},
        {'from': 'q8', 'to': 'q9', 'label': '0-9', 'type': 'digit'},
        
        # New format path (q9 -> q10 -> q11 -> accept)
        {'from': 'q9', 'to': 'q10', 'label': '0-9', 'type': 'digit'},
        {'from': 'q10', 'to': 'q11', 'label': '0-9', 'type': 'digit'},
        {'from': 'q11', 'to': 'q_accept_new', 'label': '0-9', 'type': 'digit'},
        
        # Old format path (q9 -> accept with V/X)
        {'from': 'q9', 'to': 'q_accept_old', 'label': 'V, X', 'type': 'suffix'},
    ]
    
    return {
        'nodes': nodes,
        'edges': edges,
        'start_state': 'q0',
        'accept_states': ['q_accept_old', 'q_accept_new'],
        'description': 'DFA for Sri Lankan NIC Validation'
    }


def generate_legend() -> List[Dict]:
    """
    Generate legend for state diagram
    
    Returns:
        List of legend items
    """
    return [
        {
            'type': 'start',
            'label': 'Start State',
            'description': 'Initial state (q0)',
            'color': '#4CAF50'
        },
        {
            'type': 'normal',
            'label': 'Normal State',
            'description': 'Processing states',
            'color': '#2196F3'
        },
        {
            'type': 'branch',
            'label': 'Branch State',
            'description': 'Format differentiation point (q9)',
            'color': '#FF9800'
        },
        {
            'type': 'accept',
            'label': 'Accept State',
            'description': 'Valid NIC format accepted',
            'color': '#4CAF50'
        },
        {
            'type': 'reject',
            'label': 'Reject State',
            'description': 'Invalid format rejected',
            'color': '#F44336'
        }
    ]


def get_state_colors() -> Dict[str, str]:
    """
    Get color mapping for different state types
    
    Returns:
        Dictionary mapping state types to colors
    """
    return {
        'start': '#4CAF50',      # Green
        'normal': '#2196F3',     # Blue
        'branch': '#FF9800',     # Orange
        'accept': '#4CAF50',     # Green
        'reject': '#F44336',     # Red
        'active': '#9C27B0',     # Purple (for current state in animation)
    }


def generate_step_by_step_example(nic: str) -> List[Dict]:
    """
    Generate step-by-step DFA execution for an example NIC
    
    Args:
        nic: NIC number to process
        
    Returns:
        List of steps showing state transitions
    """
    from nic_validator import NICValidator
    
    validator = NICValidator()
    result = validator.validate(nic)
    
    steps = []
    for i, (state, char) in enumerate(zip(result['state_history'], [''] + result['char_history'])):
        step = {
            'step': i,
            'state': state,
            'char': char if char else 'START',
            'description': validator.state_descriptions.get(state, ''),
            'remaining': nic[i:] if i < len(nic) else ''
        }
        steps.append(step)
    
    return steps


def format_transition_table_html() -> str:
    """
    Generate HTML formatted transition table
    
    Returns:
        HTML string for transition table
    """
    from nic_validator import NICValidator
    
    validator = NICValidator()
    table = validator.get_transition_table()
    
    html = """
    <table class="transition-table">
        <thead>
            <tr>
                <th>Current State</th>
                <th>Input Symbol</th>
                <th>Next State</th>
            </tr>
        </thead>
        <tbody>
    """
    
    for state in sorted(table.keys()):
        transitions = table[state]
        for symbol, next_state in sorted(transitions.items()):
            symbol_display = '0-9' if symbol == 'digit' else symbol
            html += f"""
            <tr>
                <td>{state}</td>
                <td>{symbol_display}</td>
                <td>{next_state}</td>
            </tr>
            """
    
    html += """
        </tbody>
    </table>
    """
    
    return html


if __name__ == "__main__":
    # Test visualization data generation
    import json
    
    print("Generating DFA visualization data...\n")
    
    diagram_data = generate_state_diagram_data()
    print(f"Generated {len(diagram_data['nodes'])} nodes and {len(diagram_data['edges'])} edges")
    
    print("\nSample step-by-step execution for '993451234V':")
    steps = generate_step_by_step_example('993451234V')
    for step in steps[:5]:  # Show first 5 steps
        print(f"  Step {step['step']}: {step['state']} - Read '{step['char']}' - {step['description']}")
    
    print(f"\n✓ Visualization data generation successful!")
