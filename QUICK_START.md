# QUICK START GUIDE

## 🎯 Smart Expense Sharing System - 5 Minute Setup

### Prerequisites
- **Python 3.8+** installed
- **pip** (Python package manager)
- **Git** (optional, for cloning)

---

## 📦 Installation (2 minutes)

### Step 1: Navigate to Project Directory
```bash
cd e:\D drive\SE\Assig_2
```

### Step 2: Create Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed pytest-7.4.3 streamlit-1.28.1 pandas-2.1.3
```

---

## ▶️ Running the Application (1 minute)

### Option A: Web UI (Recommended) 🌐
```bash
streamlit run ui/app.py
```

**Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Then open browser at: **http://localhost:8501**

### Option B: CLI Demo 💻
```bash
python demo.py
```

### Option C: Run Tests ✅
```bash
# All tests
pytest tests/ -v

# Unit tests only
pytest tests/unit/ -v

# Integration tests only
pytest tests/integration/ -v

# With coverage report
pytest tests/ --cov=src --cov-report=html
```

---

## 🎮 Using the Web UI (2 minutes)

### Step 1: Dashboard
- See overview of users, groups, and expenses
- View current balances

### Step 2: Create Users
- Go to "User Management" tab
- Enter name, email, phone numbers
- Click "Create User"

### Step 3: Create Group
- Go to "Group Management" tab
- Enter group name
- Select admin user
- Add members

### Step 4: Add Expense
- Go to "Add Expense" tab
- Select group
- Select who paid
- Enter amount
- Choose split type (equal/exact/percentage)
- Select participants
- Click "Add Expense"

### Step 5: View Settlements
- Go to "Settlements" tab
- See who owes whom
- View required transactions
- Check for circular debts

---

## 📋 Project Structure

```
Assig_2/
├── src/                          # Main source code
│   ├── models/                   # Data models
│   │   ├── user.py
│   │   ├── group.py
│   │   ├── expense.py
│   │   └── transaction.py
│   ├── services/                 # Business logic
│   │   ├── user_service.py
│   │   ├── group_service.py
│   │   ├── expense_service.py
│   │   ├── balance_calculator.py    # ALGORITHM 2
│   │   └── settlement_engine.py     # ALGORITHM 3
│   ├── utils/
│   │   └── validator.py
│   └── app.py                    # Main coordinator
├── tests/                        # Test suite
│   ├── unit/
│   │   ├── test_user.py         # 7 unit tests
│   │   └── test_expense.py      # 6 unit tests
│   └── integration/
│       └── test_integration.py  # 8 integration tests
├── ui/
│   └── app.py                    # Streamlit web UI
├── docs/
│   ├── MANUAL_TEST_CASES.md     # 45 manual test cases
│   ├── TEST_REPORT.md           # Comprehensive test report
│   └── ALGORITHMS.md            # Algorithm explanations
├── demo.py                       # CLI demonstration
├── requirements.txt              # Dependencies
├── README.md                     # Full documentation
└── QUICK_START.md               # This file!
```

---

## 📊 Key Features

### 1. User Management
- ✅ Create users with unique emails
- ✅ Add multiple contact numbers
- ✅ Email validation
- ✅ Phone number validation

### 2. Group Management
- ✅ Create expense groups
- ✅ Add/remove members
- ✅ Assign admin roles
- ✅ Track group expenses

### 3. Expense Management
- ✅ Equal split (divide equally)
- ✅ Exact split (specify amounts)
- ✅ Percentage split (specify percentages)
- ✅ Multiple expenses support

### 4. Balance Calculation (Algorithm 2)
- ✅ Calculate net balances
- ✅ Determine who owes whom
- ✅ Handle multiple expenses
- ✅ Floating point precision

### 5. Debt Simplification (Algorithm 3)
- ✅ Minimize transaction count
- ✅ Greedy matching algorithm
- ✅ Partial settlements
- ✅ Efficiency metrics

### 6. Circular Debt Detection
- ✅ DFS-based cycle detection
- ✅ Graph analysis
- ✅ Warning system

---

## 🧪 Test Information

### Automated Tests (21 total)
- **Unit Tests:** 13 cases
  - User creation and validation
  - Expense splitting
  - Input validation
  
- **Integration Tests:** 8 cases
  - Balance calculation
  - Settlement optimization
  - End-to-end scenarios

### Manual Tests (45 total)
- **Functional:** 25 test cases
- **Boundary:** 15 test cases
- **Equivalence:** 3 test cases
- **Edge Cases:** 5 test cases

### Run All Tests
```bash
pytest tests/ -v

# Expected output:
# ==================== 21 passed in 0.45s ====================
```

---

## 📚 Documentation

| Document | Purpose | Location |
|----------|---------|----------|
| README.md | Full project documentation | Root directory |
| QUICK_START.md | This file - quick setup | Root directory |
| ALGORITHMS.md | Algorithm explanations | docs/ |
| TEST_REPORT.md | Comprehensive test report | docs/ |
| MANUAL_TEST_CASES.md | 45 manual test cases | docs/ |

---

## 🎓 Example Scenario

```
Three friends on a trip:
- Ali: 03001234567
- Sara: 03009876543
- Ahmed: 03112223333

Expenses:
1. Ali pays Rs. 3000 for dinner (split equally)
   → Each person owes: Rs. 1000

2. Sara pays Rs. 1500 for fuel (split equally)
   → Each person owes: Rs. 500

Final Balances:
- Ali: +Rs. 1500 (owed)
- Sara: 0 (settled)
- Ahmed: -Rs. 1500 (owes)

Settlement:
Ahmed pays Ali: Rs. 1500
```

---

## ⚡ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'src'"
**Solution:** Run from project root directory
```bash
cd e:\D drive\SE\Assig_2
python demo.py  # or streamlit run ui/app.py
```

### Error: "Python not found"
**Solution:** Install Python from python.org or add to PATH

### Error: "Port 8501 already in use"
**Solution:** Use a different port
```bash
streamlit run ui/app.py --server.port 8502
```

### Virtual environment not activating
**Solution:** Make sure you're in correct directory
```bash
cd e:\D drive\SE\Assig_2
.\venv\Scripts\Activate.ps1  # Windows PowerShell
```

---

## 💡 Quick Tips

1. **Create sample data fast:**
   ```bash
   python demo.py  # Runs demo with sample data
   ```

2. **Run specific test:**
   ```bash
   pytest tests/unit/test_user.py -v
   ```

3. **Generate coverage report:**
   ```bash
   pytest tests/ --cov=src --cov-report=html
   ```

4. **Deactivate virtual environment:**
   ```bash
   deactivate
   ```

5. **Check Python version:**
   ```bash
   python --version  # Should be 3.8+
   ```

---

## 🎯 Next Steps

1. **Try the UI:** `streamlit run ui/app.py`
2. **Run the demo:** `python demo.py`
3. **Run tests:** `pytest tests/ -v`
4. **Read documentation:** Check `docs/` folder
5. **Explore code:** Start with `src/app.py`

---

## 📞 Support

For questions or issues:
1. Check README.md for full documentation
2. Review ALGORITHMS.md for algorithm details
3. Check TEST_REPORT.md for testing information
4. Review the code with inline comments

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Demo runs successfully (`python demo.py`)
- [ ] Tests pass (`pytest tests/ -v`)
- [ ] Web UI works (`streamlit run ui/app.py`)

---

**Ready to go! Start with:** `streamlit run ui/app.py` 🚀
