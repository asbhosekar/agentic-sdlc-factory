#!/usr/bin/env python
"""
SDLC Crew - Agentic System for End-to-End Software Development
This script demonstrates a multi-agent AI system that creates a complete
banking application from scratch using CrewAI.

Agents:
1. Project Tech Lead - Breaks down requirements into technical specs
2. Python Developer - Writes the actual code (saves to files)
3. Software Tester - Creates unit tests (saves to files)
4. Documentation Specialist - Writes README docs (saves to files)
"""
import os
import sys
from datetime import datetime

# Add src to path for imports
src_path = os.path.join(os.path.dirname(__file__), '..', '..')
sys.path.insert(0, src_path)

from coder_agent_crewai.agents.sdlc_crew import SDLCCrew


def main():
    # Banking System Feature Description
    feature_description = """
    Build a Simple Banking System in Python with the following features:

    1. **Account Management**
       - Open a new bank account with account holder name and initial deposit
       - Generate unique account numbers
       - Store account information (name, account number, balance, creation date)

    2. **Transactions**
       - Deposit money into an account
       - Withdraw money from an account (with balance validation)
       - Transfer money between accounts
       - Each transaction should be recorded with timestamp, type, and amount

    3. **Transaction Reports**
       - View account balance
       - View transaction history for an account
       - Generate account statement

    4. **Data Persistence**
       - Save all accounts and transactions to JSON files
       - Load data on startup

    5. **User Interface**
       - Simple command-line menu interface
       - Clear prompts and error messages
       - Input validation

    Technical Requirements:
    - Use Python classes (BankAccount, Transaction, Bank)
    - Implement proper encapsulation
    - Handle edge cases (insufficient funds, invalid inputs, etc.)
    - Use datetime for timestamps
    - Use JSON for data storage
    """

    print("=" * 70)
    print("🚀 SDLC CREW - AGENTIC SOFTWARE DEVELOPMENT SYSTEM")
    print("=" * 70)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 70)
    print("\n📋 PROJECT: Banking System")
    print("\n👥 AGENTS:")
    print("   1. Project Tech Lead    - Requirements & Architecture")
    print("   2. Python Developer     - Code Implementation")
    print("   3. Software Tester      - Unit Tests")
    print("   4. Documentation Spec   - README & Docs")
    print("-" * 70)
    print("\n🔄 Starting Agent Collaboration...\n")

    # Run the SDLC Crew
    crew = SDLCCrew()
    result = crew.kickoff(feature_description)

    print("\n" + "=" * 70)
    print("✅ SDLC CREW - EXECUTION COMPLETE")
    print("=" * 70)
    print(f"Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Check what files were created
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output', 'banking_system')
    if os.path.exists(output_dir):
        files = os.listdir(output_dir)
        print(f"\n📁 FILES CREATED BY AGENTS ({len(files)}):")
        for f in files:
            filepath = os.path.join(output_dir, f)
            size = os.path.getsize(filepath)
            print(f"   ✓ {f} ({size} bytes)")
    
    print("\n" + "=" * 70)

    return result


if __name__ == "__main__":
    main()

