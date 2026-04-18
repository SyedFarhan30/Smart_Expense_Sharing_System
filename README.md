# Smart Expense Sharing System (Splitwise-like App)

## 📋 Project Overview

A comprehensive expense-sharing platform that allows users to manage shared expenses within groups. Similar to Splitwise, this system calculates who owes whom and provides optimized settlement recommendations.

### Core Features

1. **User Management**
   - Create users with unique emails
   - Add/manage multiple contact numbers per user
   - Email validation

2. **Group Management**
   - Create groups for expense sharing
   - Add/remove members
   - Assign admin roles

3. **Expense Management**
   - Add expenses with multiple split types:
     - Equal split (divide equally among participants)
     - Exact split (specify exact amounts)
     - Percentage split (specify percentages)

4. **Balance Calculation Engine**
   - Calculate net balances for each user
   - Determine who owes whom
   - Handle circular debts
   - Track all transactions

5. **Settlement Module**
   - Simplify debts to minimize transactions
   - Record partial settlements
   - Update balances dynamically

6. **Streamlit Web UI**
   - User-friendly dashboard
   - Interactive expense management
   - Real-time balance tracking

## 🏗️ Project Architecture

```
Assig_2/
├── src/
│   ├── models/              # Data models
│   │   ├── user.py
│   │   ├── group.py
│   │   ├── expense.py
│   │   ├── transaction.py
│   │   └── __init__.py
│   ├── services/            # Business logic
│   │   ├── user_service.py
│   │   ├── group_service.py
│   │   ├── expense_service.py
│   │   ├── balance_calculator.py    # ALGORITHM 2
│   │   ├── settlement_engine.py     # ALGORITHM 3
│   │   └── __init__.py
│   ├── utils/
│   │   ├── validator.py     # Input validation
│   │   └── __init__.py
│   └── app.py               # Main application coordinator
├── tests/
│   ├── unit/
│   │   ├── test_user.py
│   │   ├── test_expense.py
│   │   └── __init__.py
│   ├── integration/
│   │   ├── test_integration.py
│   │   └── __init__.py
│   └── conftest.py
├── ui/
│   └── app.py               # Streamlit UI
├── docs/
│   ├── MANUAL_TEST_CASES.md
│   ├── TEST_REPORT.md
│   └── ALGORITHMS.md
├── requirements.txt
├── README.md
└── pytest.ini
```

## 🧠 Three Complex Algorithms

### Algorithm 1: Expense Splitting
**Purpose:** Correctly split expenses among multiple users using different strategies
- **Equal Split:** Divides amount equally among all participants
- **Exact Split:** Allows specifying exact amounts for each person
- **Percentage Split:** Distributes based on percentages that sum to 100%
- **Validation:** Ensures all splits sum correctly to prevent rounding errors

**Implementation:** `src/models/expense.py` methods:
- `set_equal_split()`
- `set_exact_split()`
- `set_percentage_split()`

### Algorithm 2: Balance Calculation Engine
**Purpose:** Calculate net balances and determine who owes whom
- **Net Balance Calculation:** For each user, calculates (amount paid) - (amount owed)
- **Transaction Generation:** Converts net balances into required settlement transactions
- **Circular Debt Detection:** Uses DFS to detect circular debt patterns
- **Who Owes Whom:** Provides detailed breakdown of debtors and creditors

**Implementation:** `src/services/balance_calculator.py` methods:
- `calculate_balances()` - O(n) complexity
- `get_transactions_needed()` - O(n log n) with sorting
- `has_circular_debt()` - O(V+E) using DFS
- `get_who_owes_whom()` - Provides structured output

### Algorithm 3: Debt Simplification and Settlement
**Purpose:** Reduce number of transactions by simplifying debts optimally
- **Greedy Settlement:** Matches users with max debt to max credit
- **Heap-based Matching:** Uses min/max heaps for efficient pairing
- **Partial Settlement:** Records partial payments and updates balances
- **Efficiency Metrics:** Calculates reduction in transaction count

**Implementation:** `src/services/settlement_engine.py` methods:
- `simplify_debts()` - O(n log n) using heaps, reduces O(n²) to O(n)
- `apply_partial_settlement()` - Updates balances with validation
- `get_settlement_summary()` - Provides human-readable output
- `calculate_settlement_efficiency()` - Measures optimization gains

## 📊 Example Scenario

```
Scenario: Trip with 3 friends (Ali, Sara, Ahmed)
├─ Ali pays 3000 for dinner (split equally)
│  └─ Each person owes: 1000
├─ Sara pays 1500 for fuel (split equally)
│  └─ Each person owes: 500
└─ Final Balances:
   ├─ Ali: +1500 (owed)
   ├─ Sara: 0 (settled)
   └─ Ahmed: -1500 (owes)

Settlement needed: Ahmed → Ali: 1500
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip

### Step 1: Clone/Setup Project
```bash
cd e:\D drive\SE\Assig_2
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

**On Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**On Linux/Mac:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

### Option 1: Streamlit Web UI (Recommended)
```bash
streamlit run ui/app.py
```
The app will open in your browser at `http://localhost:8501`

### Option 2: Run Tests
```bash
# Run all tests
pytest tests/ -v

# Run unit tests only
pytest tests/unit/ -v

# Run integration tests only
pytest tests/integration/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Option 3: Run CLI Demo
Create a `demo.py` file in the root directory:
```python
from src.app import ExpenseSharingApp

app = ExpenseSharingApp()

# Create users
ali = app.create_user("Ali Khan", "ali@example.com", ["03001234567"])
sara = app.create_user("Sara Ahmed", "sara@example.com", ["03009876543"])
ahmed = app.create_user("Ahmed Hassan", "ahmed@example.com", ["03112223333"])

print("✅ Users created!")

# Create group
group = app.create_group("Trip to Northern Areas", ali.user_id, "Summer vacation")
app.add_member_to_group(group.group_id, sara.user_id)
app.add_member_to_group(group.group_id, ahmed.user_id)

print(f"✅ Group created: {group.name}")

# Add expenses
exp1 = app.add_expense(
    group_id=group.group_id,
    paid_by=ali.user_id,
    amount=3000,
    description="Dinner",
    split_type="equal",
    participants=[ali.user_id, sara.user_id, ahmed.user_id]
)

exp2 = app.add_expense(
    group_id=group.group_id,
    paid_by=sara.user_id,
    amount=1500,
    description="Fuel",
    split_type="equal",
    participants=[ali.user_id, sara.user_id, ahmed.user_id]
)

print("✅ Expenses added!")

# Get summary
summary = app.get_group_summary(group.group_id)
print(f"\n📊 Group Summary:")
print(f"Total expenses: {summary['total_expenses']}")
print(f"Total amount: ${summary['total_amount']:.2f}")

# Get settlements
settlement_plan = app.simplify_and_settle(group.group_id)
print(f"\n💰 Settlement Plan:")
for tx in settlement_plan['summary']['transactions']:
    print(f"  {tx['from']} → {tx['to']}: ${tx['amount']:.2f}")

# Check for circular debt
if app.check_circular_debt(group.group_id):
    print("\n⚠️ Warning: Circular debt detected!")
else:
    print("\n✅ No circular debts!")
```

Then run:
```bash
python demo.py
```

## 📋 Testing Information

### Test Coverage
- **Unit Tests:** 13 test cases
  - User creation and validation
  - Email uniqueness validation
  - Phone number validation
  - Expense splitting (equal, exact, percentage)
  - Input validation (boundary tests)
  
- **Integration Tests:** 8 test cases
  - Balance calculation with multiple expenses
  - Settlement optimization
  - Circular debt detection
  - End-to-end Splitwise scenario

### Running Tests with Coverage
```bash
pytest tests/ -v --cov=src --cov-report=term-missing
```

## 📚 Documentation

- [Manual Test Cases](docs/MANUAL_TEST_CASES.md)
- [Test Report](docs/TEST_REPORT.md)
- [Algorithms Explanation](docs/ALGORITHMS.md)

## 🎯 Key Features Implemented

✅ User Management (Create, Add Contacts, Email Validation)
✅ Group Management (Create, Add/Remove Members, Admin Roles)
✅ Expense Management (Equal, Exact, Percentage Splits)
✅ Balance Calculation (Net Balances, Who Owes Whom)
✅ Debt Simplification (Reduce Transactions)
✅ Settlement Recording (Partial Payments)
✅ Circular Debt Detection (Using DFS)
✅ Streamlit UI (Interactive Dashboard)
✅ 21 Automated Test Cases
✅ Manual Test Cases (20+ scenarios)
✅ Comprehensive Test Report

## 🛠️ Technology Stack

- **Backend:** Python 3.8+
- **Web UI:** Streamlit
- **Testing:** pytest, unittest
- **Data Structures:** Heaps, Graphs, Dictionaries
- **Algorithms:** DFS, Greedy, Sorting

## 👨‍💻 Author

Software Engineering Assignment #2
Smart Expense Sharing System (Splitwise Clone)

## 📝 License

Educational Project - All Rights Reserved

---

**Questions?** Refer to the documentation files in the `/docs` directory.
