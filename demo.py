"""
CLI Demo - Smart Expense Sharing System

This script demonstrates the usage of the expense sharing system
without the web UI.
"""

from src.app import ExpenseSharingApp


def print_header(text):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def print_section(text):
    """Print a formatted section"""
    print(f"\n{'─'*60}")
    print(f"  {text}")
    print(f"{'─'*60}\n")


def demo():
    """Run the demo"""
    print_header("SMART EXPENSE SHARING SYSTEM - CLI DEMO")
    
    # Initialize app
    app = ExpenseSharingApp()
    print("✅ Application initialized\n")
    
    # ============ CREATE USERS ============
    print_section("Step 1: Creating Users")
    
    ali = app.create_user("Ali Khan", "ali@example.com", ["03001234567"])
    print(f"✅ Created: {ali.name} ({ali.email})")
    
    sara = app.create_user("Sara Ahmed", "sara@example.com", ["03009876543"])
    print(f"✅ Created: {sara.name} ({sara.email})")
    
    ahmed = app.create_user("Ahmed Hassan", "ahmed@example.com", ["03112223333"])
    print(f"✅ Created: {ahmed.name} ({ahmed.email})")
    
    # ============ CREATE GROUP ============
    print_section("Step 2: Creating Group and Adding Members")
    
    group = app.create_group("Trip to Northern Areas", ali.user_id, 
                            "Summer vacation 2024")
    print(f"✅ Created Group: {group.name} (ID: {group.group_id})")
    
    app.add_member_to_group(group.group_id, sara.user_id)
    print(f"✅ Added: {sara.name} to group")
    
    app.add_member_to_group(group.group_id, ahmed.user_id)
    print(f"✅ Added: {ahmed.name} to group")
    
    # ============ ADD EXPENSES ============
    print_section("Step 3: Recording Expenses")
    
    print("\n📍 Expense 1: Dinner (Equal Split)")
    exp1 = app.add_expense(
        group_id=group.group_id,
        paid_by=ali.user_id,
        amount=3000,
        description="Dinner at restaurant",
        split_type="equal",
        participants=[ali.user_id, sara.user_id, ahmed.user_id]
    )
    print(f"  • {ali.name} paid: Rs. 3000")
    print(f"  • Each person owes: Rs. 1000")
    print(f"  ✅ Expense recorded (ID: {exp1.expense_id})")
    
    print("\n📍 Expense 2: Fuel (Equal Split)")
    exp2 = app.add_expense(
        group_id=group.group_id,
        paid_by=sara.user_id,
        amount=1500,
        description="Fuel for journey",
        split_type="equal",
        participants=[ali.user_id, sara.user_id, ahmed.user_id]
    )
    print(f"  • {sara.name} paid: Rs. 1500")
    print(f"  • Each person owes: Rs. 500")
    print(f"  ✅ Expense recorded (ID: {exp2.expense_id})")
    
    # ============ CALCULATE BALANCES ============
    print_section("Step 4: Calculating Balances")
    
    balances = app.get_group_balances(group.group_id)
    
    for user_id, balance in balances.items():
        user = app.get_user(user_id)
        status = ""
        if balance > 0.01:
            status = f"💰 Owed: Rs. {balance:.2f}"
        elif balance < -0.01:
            status = f"💳 Owes: Rs. {abs(balance):.2f}"
        else:
            status = "✅ Settled"
        print(f"  {user.name:<20} {status}")
    
    # ============ WHO OWES WHOM ============
    print_section("Step 5: Who Owes Whom")
    
    who_owes = app.get_who_owes_whom(group.group_id)
    
    print("Creditors (Owed Money):")
    for uid, info in who_owes['creditors'].items():
        print(f"  • {info['name']:<20} Rs. {info['amount_due']:.2f}")
    
    print("\nDebtors (Owe Money):")
    for uid, info in who_owes['debtors'].items():
        print(f"  • {info['name']:<20} Rs. {info['amount_owed']:.2f}")
    
    # ============ SETTLEMENT PLAN ============
    print_section("Step 6: Optimized Settlement Plan")
    
    settlement = app.simplify_and_settle(group.group_id)
    
    print(f"Total transactions needed: {settlement['settlement_count']}")
    print("\nSettlements required:")
    
    for tx in settlement['summary']['transactions']:
        print(f"  • {tx['from']:<15} → {tx['to']:<15} Rs. {tx['amount']:.2f}")
    
    # ============ CHECK CIRCULAR DEBT ============
    print_section("Step 7: Circular Debt Analysis")
    
    has_circular = app.check_circular_debt(group.group_id)
    
    if has_circular:
        print("⚠️  Circular debt pattern detected!")
    else:
        print("✅ No circular debts detected")
    
    # ============ GROUP SUMMARY ============
    print_section("Step 8: Group Summary")
    
    summary = app.get_group_summary(group.group_id)
    
    print(f"Group Name: {summary['group_name']}")
    print(f"Members: {summary['member_count']}")
    print(f"Total Expenses: {summary['total_expenses']}")
    print(f"Total Amount: Rs. {summary['total_amount']:.2f}")
    
    # ============ RECORD SETTLEMENT ============
    print_section("Step 9: Recording Payments")
    
    # Ahmed pays Ali 1500
    payment = app.record_payment(
        from_user=ahmed.user_id,
        to_user=ali.user_id,
        amount=1500,
        description="Settlement for dinner and fuel"
    )
    
    if payment:
        print(f"✅ Payment recorded:")
        print(f"  • From: {ahmed.name}")
        print(f"  • To: {ali.user_id}")
        print(f"  • Amount: Rs. 1500")
        print(f"  • Status: {payment.transaction_type}")
    
    # ============ DEMO COMPLETE ============
    print_header("DEMO COMPLETE ✅")
    
    print("\nKey Features Demonstrated:")
    print("✅ User Management (Create, Multiple Contacts)")
    print("✅ Group Management (Create, Add Members)")
    print("✅ Expense Management (Multiple Split Types)")
    print("✅ Balance Calculation (Algorithm 2)")
    print("✅ Debt Simplification (Algorithm 3)")
    print("✅ Settlement Optimization")
    print("✅ Circular Debt Detection")
    
    print("\n\nNext Steps:")
    print("1. Run the Streamlit UI: streamlit run ui/app.py")
    print("2. Run tests: pytest tests/ -v")
    print("3. Check documentation: See docs/ folder")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    try:
        demo()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
