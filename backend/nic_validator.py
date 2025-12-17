"""
Sri Lankan NIC Number Validator - DFA Implementation
Automata Theory Make-Up Assignment

This module implements a Deterministic Finite Automaton (DFA) to validate
Sri Lankan National Identity Card (NIC) numbers.

Supports:
- Old format: 9 digits + V/X (e.g., 993451234V)
- New format: 12 digits (e.g., 199934512345)

Author: Automata Theory Student
Date: December 2025
"""

from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import calendar


class NICValidator:
    """
    DFA-based validator for Sri Lankan NIC numbers
    
    Formal Definition:
    - Q = Set of states {q0, q1, ..., q11, q_accept_old, q_accept_new, q_reject}
    - Σ = Alphabet {0-9, V, X}
    - δ = Transition function
    - q0 = Start state
    - F = Accept states {q_accept_old, q_accept_new}
    """
    
    def __init__(self):
        """Initialize DFA components"""
        # Formal DFA Components
        self.states = {
            'q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 'q9',
            'q10', 'q11', 'q_accept_old', 'q_accept_new', 'q_reject'
        }
        self.start_state = 'q0'
        self.accept_states = {'q_accept_old', 'q_accept_new'}
        self.alphabet = set('0123456789VX')
        
        # State descriptions for educational purposes
        self.state_descriptions = {
            'q0': 'Initial state',
            'q1': '1st digit processed',
            'q2': '2nd digit processed',
            'q3': '3rd digit processed',
            'q4': '4th digit processed',
            'q5': '5th digit processed',
            'q6': '6th digit processed',
            'q7': '7th digit processed',
            'q8': '8th digit processed',
            'q9': '9th digit processed (branching point)',
            'q10': '10th digit processed (new format path)',
            'q11': '11th digit processed (new format path)',
            'q_accept_old': 'Accept state (old format)',
            'q_accept_new': 'Accept state (new format)',
            'q_reject': 'Reject state'
        }
        
    def transition(self, state: str, char: str) -> str:
        """
        Transition function δ: Q × Σ → Q
        
        Args:
            state: Current state
            char: Input character
            
        Returns:
            Next state based on DFA transition rules
        """
        if char not in self.alphabet:
            return 'q_reject'
        
        # Digit transitions - linear path through states
        if char.isdigit():
            transitions = {
                'q0': 'q1',
                'q1': 'q2',
                'q2': 'q3',
                'q3': 'q4',
                'q4': 'q5',
                'q5': 'q6',
                'q6': 'q7',
                'q7': 'q8',
                'q8': 'q9',
                'q9': 'q10',  # Critical branching point
                'q10': 'q11',
                'q11': 'q_accept_new'
            }
            return transitions.get(state, 'q_reject')
        
        # V/X transitions - old format termination
        if char in 'VX':
            if state == 'q9':
                return 'q_accept_old'
            return 'q_reject'
        
        return 'q_reject'
    
    def validate(self, nic: str) -> Dict:
        """
        Validate NIC number using DFA
        
        Args:
            nic: NIC number string
            
        Returns:
            Comprehensive validation result dictionary
        """
        # Preprocessing
        original_nic = nic
        nic = nic.strip().upper()
        
        # Track state transitions for visualization
        state = self.start_state
        state_history = [state]
        char_history = []
        
        # Process each character through DFA
        for i, char in enumerate(nic):
            char_history.append(char)
            state = self.transition(state, char)
            state_history.append(state)
            
            # Early rejection optimization
            if state == 'q_reject':
                break
        
        # Determine if DFA accepted
        is_accepted = state in self.accept_states
        error_msg = None
        
        # Additional semantic validation for accepted strings
        if is_accepted:
            is_valid, error_msg = self.semantic_validation(nic, state)
            if not is_valid:
                is_accepted = False
                state = 'q_reject'
        else:
            error_msg = self._get_rejection_reason(nic, state, state_history)
        
        # Build comprehensive result
        result = {
            'accepted': is_accepted,
            'valid': is_accepted,
            'final_state': state,
            'state_history': state_history,
            'char_history': char_history,
            'format': self._get_format(state),
            'error': error_msg,
            'nic': original_nic,
            'processed_nic': nic
        }
        
        # Extract information if valid
        if is_accepted:
            info = self.extract_info(nic)
            result['info'] = info
        
        return result
    
    def semantic_validation(self, nic: str, state: str) -> Tuple[bool, Optional[str]]:
        """
        Perform semantic validation beyond DFA structure
        
        Args:
            nic: NIC number string
            state: Final DFA state
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            if state == 'q_accept_old':
                # Old format: YYDDDSSSSV/X
                year_digits = int(nic[:2])
                day_of_year = int(nic[2:5])
                
                # Validate day of year
                adjusted_day = day_of_year - 500 if day_of_year > 500 else day_of_year
                
                if adjusted_day < 1 or adjusted_day > 366:
                    return False, f"Invalid day of year: {day_of_year} (adjusted: {adjusted_day})"
                
                # Check if day is valid for non-leap years
                if adjusted_day == 366:
                    full_year = 1900 + year_digits if year_digits > 20 else 2000 + year_digits
                    if not calendar.isleap(full_year):
                        return False, f"Day 366 is only valid for leap years (year: {full_year})"
                
            elif state == 'q_accept_new':
                # New format: YYYYDDDSSSS
                year = int(nic[:4])
                day_of_year = int(nic[4:7])
                
                # Validate year range
                current_year = datetime.now().year
                if year < 1900 or year > current_year + 1:
                    return False, f"Invalid year: {year} (must be between 1900 and {current_year + 1})"
                
                # Validate day of year
                adjusted_day = day_of_year - 500 if day_of_year > 500 else day_of_year
                
                if adjusted_day < 1 or adjusted_day > 366:
                    return False, f"Invalid day of year: {day_of_year} (adjusted: {adjusted_day})"
                
                # Check if day is valid for non-leap years
                if adjusted_day == 366:
                    if not calendar.isleap(year):
                        return False, f"Day 366 is only valid for leap years (year: {year})"
            
            return True, None
            
        except ValueError as e:
            return False, f"Invalid numeric values: {str(e)}"
    
    def extract_info(self, nic: str) -> Optional[Dict]:
        """
        Extract detailed information from valid NIC
        
        Args:
            nic: Valid NIC number string
            
        Returns:
            Dictionary with extracted information or None
        """
        nic = nic.strip().upper()
        
        try:
            if len(nic) == 10:  # Old format
                year_digits = int(nic[:2])
                full_year = 1900 + year_digits if year_digits > 20 else 2000 + year_digits
                day_of_year = int(nic[2:5])
                gender = 'Female' if day_of_year > 500 else 'Male'
                adjusted_day = day_of_year - 500 if day_of_year > 500 else day_of_year
                serial_number = nic[5:9]
                
                # Calculate approximate birth date
                birth_date = self._day_of_year_to_date(full_year, adjusted_day)
                
                return {
                    'format': 'Old (10 characters)',
                    'format_type': 'old',
                    'year_of_birth': full_year,
                    'day_of_year': adjusted_day,
                    'original_day_of_year': day_of_year,
                    'gender': gender,
                    'serial_number': serial_number,
                    'suffix': nic[9],
                    'birth_date': birth_date.strftime('%Y-%m-%d') if birth_date else None,
                    'age': datetime.now().year - full_year
                }
            
            elif len(nic) == 12:  # New format
                year = int(nic[:4])
                day_of_year = int(nic[4:7])
                gender = 'Female' if day_of_year > 500 else 'Male'
                adjusted_day = day_of_year - 500 if day_of_year > 500 else day_of_year
                serial_number = nic[7:12]
                
                # Calculate approximate birth date
                birth_date = self._day_of_year_to_date(year, adjusted_day)
                
                return {
                    'format': 'New (12 digits)',
                    'format_type': 'new',
                    'year_of_birth': year,
                    'day_of_year': adjusted_day,
                    'original_day_of_year': day_of_year,
                    'gender': gender,
                    'serial_number': serial_number,
                    'birth_date': birth_date.strftime('%Y-%m-%d') if birth_date else None,
                    'age': datetime.now().year - year
                }
            
        except (ValueError, IndexError) as e:
            return None
        
        return None
    
    def _day_of_year_to_date(self, year: int, day_of_year: int) -> Optional[datetime]:
        """Convert day of year to actual date"""
        try:
            return datetime(year, 1, 1) + timedelta(days=day_of_year - 1)
        except (ValueError, OverflowError):
            return None
    
    def _get_format(self, state: str) -> str:
        """Get format type from final state"""
        if state == 'q_accept_old':
            return 'Old Format (10 chars)'
        elif state == 'q_accept_new':
            return 'New Format (12 digits)'
        else:
            return 'Invalid'
    
    def _get_rejection_reason(self, nic: str, final_state: str, state_history: List[str]) -> str:
        """Generate helpful error message for rejected inputs"""
        if not nic:
            return "Empty input"
        
        if final_state == 'q_reject':
            # Find where rejection occurred
            reject_index = len(state_history) - 1
            
            if reject_index == 1:
                return "Invalid format: NIC must start with digits"
            elif reject_index <= 9:
                return f"Invalid character at position {reject_index}"
            elif reject_index == 10:
                if len(nic) == 10 and nic[9] not in 'VX':
                    return f"Invalid suffix '{nic[9]}': must be V or X for old format"
                return "Invalid 10th character"
            else:
                return "Invalid NIC structure"
        
        # Length-based errors
        if len(nic) < 10:
            return f"Too short: NIC must be 10 or 12 characters (got {len(nic)})"
        elif len(nic) == 11:
            return "Invalid length: NIC must be exactly 10 or 12 characters"
        elif len(nic) > 12:
            return f"Too long: NIC must be 10 or 12 characters (got {len(nic)})"
        
        return "Invalid NIC format"
    
    def get_transition_table(self) -> Dict:
        """
        Generate complete transition table for visualization
        
        Returns:
            Dictionary representation of transition table
        """
        table = {}
        
        for state in self.states:
            if state in ['q_accept_old', 'q_accept_new', 'q_reject']:
                continue
            
            table[state] = {}
            
            # Test digit transitions
            test_digit = '0'
            next_state = self.transition(state, test_digit)
            if next_state != 'q_reject':
                table[state]['digit'] = next_state
            
            # Test V/X transitions
            for char in ['V', 'X']:
                next_state = self.transition(state, char)
                if next_state != 'q_reject':
                    table[state][char] = next_state
        
        return table
    
    def get_dfa_definition(self) -> Dict:
        """
        Get formal DFA definition for documentation
        
        Returns:
            Dictionary with DFA components
        """
        return {
            'states': sorted(list(self.states)),
            'alphabet': sorted(list(self.alphabet)),
            'start_state': self.start_state,
            'accept_states': sorted(list(self.accept_states)),
            'state_descriptions': self.state_descriptions,
            'transition_table': self.get_transition_table()
        }


# Predefined test cases for validation
TEST_CASES = [
    # Valid old format - Males
    ("993451234V", True, "Valid old format - Male born in 1999, day 345"),
    ("200011234X", True, "Valid old format - Male born in 2020, day 1"),
    ("850601234V", True, "Valid old format - Male born in 1985, day 60"),
    
    # Valid old format - Females
    ("856231234V", True, "Valid old format - Female born in 1985, day 123"),
    ("995011234V", True, "Valid old format - Female born in 1999, day 1"),
    
    # Valid new format - Males
    ("199934512345", True, "Valid new format - Male born in 1999, day 345"),
    ("200000112345", True, "Valid new format - Male born in 2000, day 1"),
    ("198506012345", True, "Valid new format - Male born in 1985, day 60"),
    
    # Valid new format - Females
    ("198562312345", True, "Valid new format - Female born in 1985, day 123"),
    ("199950112345", True, "Valid new format - Female born in 1999, day 1"),
    
    # Invalid - Wrong length
    ("99345123V", False, "Invalid - too short (9 digits)"),
    ("1999345", False, "Invalid - too short"),
    ("19993451234567", False, "Invalid - too long"),
    
    # Invalid - Wrong format
    ("9934512345V", False, "Invalid - 10 digits + V (mixed format)"),
    ("993451234A", False, "Invalid - wrong suffix"),
    ("99345123VA", False, "Invalid - wrong suffix"),
    
    # Invalid - Semantic errors
    ("990001234V", False, "Invalid - day of year 0"),
    ("999991234V", False, "Invalid - day of year 999"),
    ("993671234V", False, "Invalid - day of year 367"),
    
    # Invalid - Characters
    ("ABCD12345V", False, "Invalid - contains letters"),
    ("99 451234V", False, "Invalid - contains space"),
    ("993451234v", True, "Valid - lowercase v (should be accepted after uppercase)"),
]


def run_tests(validator: NICValidator, verbose: bool = True) -> Dict:
    """
    Run all test cases
    
    Args:
        validator: NICValidator instance
        verbose: Print detailed results
        
    Returns:
        Test summary dictionary
    """
    results = {
        'total': len(TEST_CASES),
        'passed': 0,
        'failed': 0,
        'test_results': []
    }
    
    for nic, expected_valid, description in TEST_CASES:
        result = validator.validate(nic)
        passed = result['accepted'] == expected_valid
        
        if passed:
            results['passed'] += 1
        else:
            results['failed'] += 1
        
        test_result = {
            'nic': nic,
            'description': description,
            'expected': expected_valid,
            'actual': result['accepted'],
            'passed': passed,
            'result': result
        }
        results['test_results'].append(test_result)
        
        if verbose:
            status = "✓ PASS" if passed else "✗ FAIL"
            print(f"{status} | {description}")
            if not passed:
                print(f"   Expected: {expected_valid}, Got: {result['accepted']}")
                if result['error']:
                    print(f"   Error: {result['error']}")
    
    return results
