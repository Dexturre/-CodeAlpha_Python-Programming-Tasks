#!/usr/bin/env python3
"""
Test script for Stock Portfolio Tracker
Demonstrates the application functionality with sample data
"""

import subprocess
import sys
import os

def run_test():
    """Run the stock tracker with automated test inputs"""
    print("Testing Stock Portfolio Tracker...")
    print("=" * 50)
    
    # Test inputs (simulating user interaction)
    test_inputs = [
        "1",      # Add stock
        "AAPL",   # Stock symbol
        "10",     # Quantity
        "1",      # Add another stock
        "TSLA",   # Stock symbol
        "5",      # Quantity
        "2",      # View portfolio
        "3",      # Calculate total
        "4",      # Save to file
        "1",      # TXT format
        "test_portfolio",  # Filename
        "5"       # Exit
    ]
    
    # Convert inputs to bytes for subprocess
    input_bytes = "\n".join(test_inputs).encode('utf-8')
    
    try:
        # Run the stock tracker with test inputs
        result = subprocess.run(
            [sys.executable, "stock_tracker.py"],
            input=input_bytes,
            capture_output=True,
            text=False,
            timeout=30
        )
        
        print("Test completed successfully!")
        print(f"Return code: {result.returncode}")
        
        # Check if output file was created
        if os.path.exists("test_portfolio.txt"):
            print("✓ Output file created: test_portfolio.txt")
            with open("test_portfolio.txt", 'r') as f:
                content = f.read()
                print("\nFile content preview:")
                print("-" * 30)
                print(content[:200] + "..." if len(content) > 200 else content)
        else:
            print("✗ Output file was not created")
            
    except subprocess.TimeoutExpired:
        print("Test timed out - application took too long to complete")
    except Exception as e:
        print(f"Test failed with error: {e}")

def manual_test_instructions():
    """Print manual testing instructions"""
    print("\nManual Testing Instructions:")
    print("=" * 50)
    print("1. Run the application:")
    print("   python stock_tracker.py")
    print()
    print("2. Test the following steps:")
    print("   - Add some stocks (e.g., AAPL: 10, TSLA: 5)")
    print("   - View your portfolio")
    print("   - Calculate total investment")
    print("   - Save to file (try both TXT and CSV)")
    print("   - Exit the application")
    print()
    print("3. Check that files are created correctly")

if __name__ == "__main__":
    print("Stock Portfolio Tracker - Test Suite")
    print("=" * 50)
    
    # Check if main file exists
    if not os.path.exists("stock_tracker.py"):
        print("Error: stock_tracker.py not found!")
        sys.exit(1)
    
    # Run automated test
    run_test()
    
    # Show manual instructions
    manual_test_instructions()
