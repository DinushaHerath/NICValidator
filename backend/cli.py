
from nic_validator import NICValidator, TEST_CASES, run_tests
import sys


def print_banner():
    """Print application banner"""
    print("""
╔══════════════════════════════════════════════════════════╗
║   SRI LANKAN NIC NUMBER VALIDATOR                        ║
║   DFA-Based Automaton Implementation                     ║
║   Automata Theory Make-Up Assignment                     ║
╚══════════════════════════════════════════════════════════╝
    """)


def print_result(result, validator):
    """
    Print formatted validation result
    
    Args:
        result: Validation result dictionary
        validator: NICValidator instance
    """
    print("\n" + "="*70)
    print(f"NIC: {result['nic']}")
    print("="*70)
    
    if result['accepted']:
        print("✓ ACCEPTED")
        print(f"Format: {result['format']}")
        print(f"Final State: {result['final_state']}")
        
        # Display extracted information
        if 'info' in result and result['info']:
            info = result['info']
            print("\n📋 Extracted Information:")
            print(f"  • Year of Birth: {info['year_of_birth']}")
            print(f"  • Birth Date: {info['birth_date']}")
            print(f"  • Age: {info['age']} years")
            print(f"  • Day of Year: {info['day_of_year']} (original: {info['original_day_of_year']})")
            print(f"  • Gender: {info['gender']}")
            print(f"  • Serial Number: {info['serial_number']}")
            if 'suffix' in info:
                print(f"  • Suffix: {info['suffix']}")
    else:
        print("✗ REJECTED")
        print(f"Error: {result['error']}")
        print(f"Final State: {result['final_state']}")
    
    print(f"\n🔄 State Transitions ({len(result['state_history'])} states):")
    print("   " + " → ".join(result['state_history']))
    
    if result['char_history']:
        print(f"\n📝 Characters Processed: {''.join(result['char_history'])}")
    
    print("="*70)


def run_test_mode():
    """Run comprehensive test suite"""
    print("\n" + "█"*70)
    print("  TEST MODE - Running Comprehensive Test Suite")
    print("█"*70 + "\n")
    
    validator = NICValidator()
    
    print(f"Running {len(TEST_CASES)} test cases...\n")
    
    results = run_tests(validator, verbose=True)
    
    print("\n" + "█"*70)
    print(f"  TEST SUMMARY")
    print("█"*70)
    print(f"  Total Tests: {results['total']}")
    print(f"  ✓ Passed: {results['passed']}")
    print(f"  ✗ Failed: {results['failed']}")
    print(f"  Success Rate: {(results['passed']/results['total']*100):.1f}%")
    print("█"*70 + "\n")
    
    # Show failed tests if any
    if results['failed'] > 0:
        print("\n❌ Failed Tests:")
        for test in results['test_results']:
            if not test['passed']:
                print(f"  • {test['description']}")
                print(f"    NIC: {test['nic']}")
                print(f"    Expected: {test['expected']}, Got: {test['actual']}")
                if test['result']['error']:
                    print(f"    Error: {test['result']['error']}")
        print()


def run_interactive_mode():
    """Run validator in interactive mode"""
    validator = NICValidator()
    
    print("\n" + "█"*70)
    print("  INTERACTIVE MODE")
    print("█"*70)
    print("\nEnter NIC numbers to validate (or 'quit' to exit)")
    print("Examples: 993451234V, 199934512345\n")
    
    while True:
        try:
            # Get user input
            nic = input("Enter NIC: ").strip()
            
            # Check for exit commands
            if nic.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Exiting validator. Goodbye!\n")
                break
            
            # Skip empty input
            if not nic:
                continue
            
            # Validate NIC
            result = validator.validate(nic)
            print_result(result, validator)
            
        except KeyboardInterrupt:
            print("\n\n👋 Exiting validator. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


def show_dfa_info():
    """Display DFA formal definition"""
    validator = NICValidator()
    dfa = validator.get_dfa_definition()
    
    print("\n" + "█"*70)
    print("  DFA FORMAL DEFINITION")
    print("█"*70)
    
    print("\n📚 Formal Components:")
    print(f"\n1. Set of States (Q): {len(dfa['states'])} states")
    for state in dfa['states']:
        desc = dfa['state_descriptions'].get(state, '')
        print(f"   • {state:20} - {desc}")
    
    print(f"\n2. Alphabet (Σ): {{{', '.join(sorted(dfa['alphabet']))}}}")
    
    print(f"\n3. Start State (q₀): {dfa['start_state']}")
    
    print(f"\n4. Accept States (F): {{{', '.join(dfa['accept_states'])}}}")
    
    print("\n5. Transition Function (δ):")
    for state, transitions in sorted(dfa['transition_table'].items()):
        print(f"   {state}:")
        for symbol, next_state in transitions.items():
            if symbol == 'digit':
                print(f"      δ({state}, 0-9) → {next_state}")
            else:
                print(f"      δ({state}, {symbol}) → {next_state}")
    
    print("\n" + "█"*70)
    
    print("\n📊 DFA Characteristics:")
    print("  • Type: Deterministic Finite Automaton")
    print("  • Purpose: Validate Sri Lankan NIC numbers")
    print("  • Formats Accepted:")
    print("     - Old format: 9 digits + V/X (e.g., 993451234V)")
    print("     - New format: 12 digits (e.g., 199934512345)")
    print("  • Key Features:")
    print("     - Branching at state q9 for format differentiation")
    print("     - Semantic validation for date and year constraints")
    print("     - Gender identification (day > 500 indicates female)")
    print("\n" + "█"*70 + "\n")


def validate_single_nic(nic: str):
    """Validate a single NIC from command line argument"""
    validator = NICValidator()
    result = validator.validate(nic)
    print_result(result, validator)


def show_examples():
    """Show example NIC numbers"""
    print("\n" + "█"*70)
    print("  EXAMPLE NIC NUMBERS")
    print("█"*70 + "\n")
    
    print("Valid Old Format (9 digits + V/X):")
    print("  • 993451234V - Male born in 1999, day 345")
    print("  • 856231234V - Female born in 1985, day 123")
    print("  • 200011234X - Male born in 2020, day 1")
    
    print("\nValid New Format (12 digits):")
    print("  • 199934512345 - Male born in 1999, day 345")
    print("  • 198562312345 - Female born in 1985, day 123")
    print("  • 200000112345 - Male born in 2000, day 1")
    
    print("\n💡 Format Explanation:")
    print("  Old: YY DDD SSSS V/X")
    print("       ↑   ↑    ↑   ↑")
    print("       |   |    |   Suffix (V or X)")
    print("       |   |    Serial number")
    print("       |   Day of year (add 500 for females)")
    print("       Year (last 2 digits)")
    
    print("\n  New: YYYY DDD SSSSS")
    print("       ↑    ↑   ↑")
    print("       |    |   Serial number")
    print("       |    Day of year (add 500 for females)")
    print("       Year (full 4 digits)")
    
    print("\n" + "█"*70 + "\n")


def show_help():
    """Show help information"""
    print("\n" + "█"*70)
    print("  HELP - AVAILABLE COMMANDS")
    print("█"*70 + "\n")
    
    print("Usage: python cli.py [command] [arguments]\n")
    
    print("Commands:")
    print("  test                    Run comprehensive test suite")
    print("  interactive, -i         Run in interactive mode")
    print("  dfa                     Show DFA formal definition")
    print("  examples               Show example NIC numbers")
    print("  validate <NIC>         Validate a specific NIC number")
    print("  help, -h, --help       Show this help message")
    
    print("\nExamples:")
    print("  python cli.py test")
    print("  python cli.py interactive")
    print("  python cli.py validate 993451234V")
    print("  python cli.py dfa")
    
    print("\n" + "█"*70 + "\n")


def main():
    """Main CLI entry point"""
    print_banner()
    
    # Parse command line arguments
    if len(sys.argv) == 1:
        # No arguments - show menu
        print("\nSelect mode:")
        print("1. Run test cases")
        print("2. Interactive mode")
        print("3. Show DFA definition")
        print("4. Show examples")
        print("5. Help")
        
        try:
            choice = input("\nEnter choice (1-5): ").strip()
            
            if choice == '1':
                run_test_mode()
            elif choice == '2':
                run_interactive_mode()
            elif choice == '3':
                show_dfa_info()
            elif choice == '4':
                show_examples()
            elif choice == '5':
                show_help()
            else:
                print("Invalid choice. Showing help...")
                show_help()
                
        except KeyboardInterrupt:
            print("\n\n👋 Exiting. Goodbye!\n")
    
    else:
        # Process command line arguments
        command = sys.argv[1].lower()
        
        if command in ['test', 'tests']:
            run_test_mode()
        elif command in ['interactive', '-i', 'i']:
            run_interactive_mode()
        elif command in ['dfa', 'definition']:
            show_dfa_info()
        elif command in ['examples', 'example']:
            show_examples()
        elif command in ['validate', 'check'] and len(sys.argv) > 2:
            validate_single_nic(sys.argv[2])
        elif command in ['help', '-h', '--help', '?']:
            show_help()
        else:
            print(f"❌ Unknown command: {command}")
            show_help()


if __name__ == "__main__":
    main()
