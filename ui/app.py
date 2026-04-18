"""Streamlit UI for Smart Expense Sharing System"""
import sys
import os
from pathlib import Path

# Add project root to path so imports work from Streamlit
project_root = str(Path(__file__).parent.parent)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import streamlit as st
import pandas as pd
from src.app import ExpenseSharingApp

# Initialize app
if 'app' not in st.session_state:
    st.session_state.app = ExpenseSharingApp()

app = st.session_state.app

# Streamlit configuration
st.set_page_config(page_title="Smart Expense Sharing", layout="wide", initial_sidebar_state="expanded")
st.title("💰 Smart Expense Sharing System (Like Splitwise)")
st.markdown("---")

# Sidebar navigation
with st.sidebar:
    st.header("Navigation")
    page = st.radio(
        "Select Page",
        ["Dashboard", "User Management", "Group Management", "Add Expense", "Settlements"]
    )
    st.markdown("---")
    st.write("**About:**")
    st.write("A mini expense-sharing platform where users can manage shared expenses within groups.")

# Dashboard
if page == "Dashboard":
    st.header("📊 Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    users = app.get_all_users()
    groups = app.group_service.get_all_groups()
    expenses = app.expense_service.get_all_expenses()
    
    with col1:
        st.metric("Total Users", len(users))
    with col2:
        st.metric("Total Groups", len(groups))
    with col3:
        st.metric("Total Expenses", len(expenses))
    
    st.markdown("---")
    
    if groups:
        st.subheader("Group Summaries")
        selected_group_id = st.selectbox(
            "Select Group",
            [g.group_id for g in groups],
            format_func=lambda x: next((g.name for g in groups if g.group_id == x), "Unknown")
        )
        
        summary = app.get_group_summary(selected_group_id)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Members", summary.get('member_count', 0))
        with col2:
            st.metric("Total Expenses", summary.get('total_expenses', 0))
        with col3:
            st.metric("Total Amount", f"${summary.get('total_amount', 0):.2f}")
        
        st.subheader("Current Balances")
        balances_data = []
        for uid, balance in summary.get('balances', {}).items():
            member_detail = summary['member_details'].get(uid, {})
            balances_data.append({
                'Member': member_detail.get('name', f'User {uid}'),
                'Balance': f"${balance:.2f}",
                'Status': '✅ Owed' if balance > 0 else ('😐 Even' if abs(balance) < 0.01 else '❌ Owes')
            })
        
        if balances_data:
            df = pd.DataFrame(balances_data)
            st.dataframe(df, use_container_width=True, hide_index=True)

# User Management
elif page == "User Management":
    st.header("👥 User Management")
    
    tab1, tab2 = st.tabs(["Create User", "View Users"])
    
    with tab1:
        st.subheader("Create New User")
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name")
            email = st.text_input("Email Address")
        
        with col2:
            phone = st.text_input("Phone Number (optional)")
        
        if st.button("Create User", key="create_user"):
            try:
                phones = [phone] if phone else None
                user = app.create_user(name, email, phones)
                st.success(f"✅ User created successfully! ID: {user.user_id}")
                st.rerun()
            except ValueError as e:
                st.error(f"❌ Error: {str(e)}")
    
    with tab2:
        st.subheader("All Users")
        users = app.get_all_users()
        
        if users:
            user_data = []
            for user in users:
                user_data.append({
                    'ID': user.user_id,
                    'Name': user.name,
                    'Email': user.email,
                    'Phones': ', '.join(user.phone_numbers) if user.phone_numbers else 'None'
                })
            
            df = pd.DataFrame(user_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No users created yet.")

# Group Management
elif page == "Group Management":
    st.header("👨‍👩‍👧‍👦 Group Management")
    
    tab1, tab2 = st.tabs(["Create Group", "Manage Groups"])
    
    with tab1:
        st.subheader("Create New Group")
        users = app.get_all_users()
        
        if users:
            name = st.text_input("Group Name")
            admin = st.selectbox("Group Admin", users, format_func=lambda u: f"{u.name} (ID: {u.user_id})")
            description = st.text_area("Description (optional)")
            
            if st.button("Create Group", key="create_group"):
                group = app.create_group(name, admin.user_id, description)
                st.success(f"✅ Group created! ID: {group.group_id}")
                st.rerun()
        else:
            st.warning("Create users first before creating groups.")
    
    with tab2:
        st.subheader("Manage Groups")
        groups = app.group_service.get_all_groups()
        
        if groups:
            selected_group = st.selectbox(
                "Select Group",
                groups,
                format_func=lambda g: f"{g.name} (ID: {g.group_id})"
            )
            
            st.write(f"**Members:** {selected_group.get_member_count()}")
            
            # Add member
            st.subheader("Add Member")
            users = app.get_all_users()
            non_members = [u for u in users if not selected_group.is_member(u.user_id)]
            
            if non_members:
                user_to_add = st.selectbox(
                    "Select User",
                    non_members,
                    format_func=lambda u: f"{u.name} (ID: {u.user_id})"
                )
                
                if st.button("Add Member", key="add_member"):
                    if app.add_member_to_group(selected_group.group_id, user_to_add.user_id):
                        st.success("✅ Member added!")
                        st.rerun()
        else:
            st.info("No groups created yet.")

# Add Expense
elif page == "Add Expense":
    st.header("💸 Add Expense")
    
    groups = app.group_service.get_all_groups()
    
    if groups and app.get_all_users():
        group = st.selectbox(
            "Select Group",
            groups,
            format_func=lambda g: f"{g.name} (ID: {g.group_id})"
        )
        
        # View and manage existing expenses
        st.subheader("📋 Group Expenses")
        expenses = app.expense_service.get_group_expenses(group.group_id)
        
        if expenses:
            expense_data = []
            for exp in expenses:
                payer = app.get_user(exp.paid_by)
                payer_name = payer.name if payer else f"User {exp.paid_by}"
                expense_data.append({
                    'ID': exp.expense_id,
                    'Paid By': payer_name,
                    'Amount': f"${exp.amount:.2f}",
                    'Description': exp.description,
                    'Split Type': exp.split_type
                })
            
            df_expenses = pd.DataFrame(expense_data)
            st.dataframe(df_expenses, use_container_width=True, hide_index=True)
            
            # Delete expense
            with st.expander("🗑️ Delete Expense"):
                exp_to_delete = st.selectbox(
                    "Select expense to delete",
                    expenses,
                    format_func=lambda e: f"${e.amount:.2f} - {e.description} (ID: {e.expense_id})",
                    key="delete_expense_select"
                )
                
                if st.button("Delete Expense", key="delete_btn"):
                    # Remove expense from service
                    if exp_to_delete.expense_id in app.expense_service.expenses:
                        del app.expense_service.expenses[exp_to_delete.expense_id]
                        st.success(f"✅ Expense ${exp_to_delete.amount:.2f} deleted!")
                        st.rerun()
        else:
            st.info("No expenses yet in this group.")
        
        st.markdown("---")
        
        # Add new expense
        st.subheader("➕ Add New Expense")
        members = app.group_service.get_group_members(group.group_id)
        members_dict = {u.user_id: u.name for u in app.get_all_users() if u.user_id in members}
        
        col1, col2 = st.columns(2)
        
        with col1:
            paid_by = st.selectbox(
                "Paid By",
                members,
                format_func=lambda uid: members_dict.get(uid, f"User {uid}")
            )
            amount = st.number_input("Amount", min_value=0.01, step=0.01)
        
        with col2:
            description = st.text_input("Description", "Expense")
            split_type = st.selectbox("Split Type", ["equal", "exact", "percentage"])
        
        st.subheader("Select Participants")
        participants = st.multiselect(
            "Who is involved?",
            members,
            default=members,
            format_func=lambda uid: members_dict.get(uid, f"User {uid}")
        )
        
        if split_type == "exact":
            st.subheader("Exact Amounts")
            splits = {}
            for uid in participants:
                splits[uid] = st.number_input(
                    f"{members_dict.get(uid, 'User')} pays",
                    min_value=0.0,
                    step=0.01,
                    key=f"exact_{uid}"
                )
        
        elif split_type == "percentage":
            st.subheader("Percentages")
            percentages = {}
            for uid in participants:
                percentages[uid] = st.number_input(
                    f"{members_dict.get(uid, 'User')} - %",
                    min_value=0.0,
                    max_value=100.0,
                    step=0.1,
                    key=f"pct_{uid}"
                )
        
        if st.button("Add Expense", key="add_expense"):
            try:
                expense = app.add_expense(
                    group.group_id,
                    paid_by,
                    amount,
                    description,
                    split_type,
                    participants if split_type == "equal" else None
                )
                
                if split_type == "exact":
                    app.set_exact_split(expense.expense_id, splits)
                elif split_type == "percentage":
                    app.set_percentage_split(expense.expense_id, percentages)
                
                st.success("✅ Expense added successfully!")
                st.rerun()
            except ValueError as e:
                st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("Create users and groups first.")

# Settlements
elif page == "Settlements":
    st.header("🤝 Settlements & Balances")
    
    groups = app.group_service.get_all_groups()
    
    if groups:
        group = st.selectbox(
            "Select Group",
            groups,
            format_func=lambda g: f"{g.name} (ID: {g.group_id})"
        )
        
        # Get settlement plan
        settlement_plan = app.simplify_and_settle(group.group_id)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Transactions Needed", settlement_plan['settlement_count'])
        
        with col2:
            if app.check_circular_debt(group.group_id):
                st.warning("⚠️ Circular debt detected!")
            else:
                st.success("✅ No circular debts")
        
        # Show balances
        st.subheader("Current Balances")
        balances = settlement_plan['balances']
        
        balance_data = []
        for uid, balance in balances.items():
            user = app.get_user(uid)
            user_name = user.name if user else f"User {uid}"
            balance_data.append({
                'User': user_name,
                'Balance': f"${balance:.2f}",
                'Status': '✅ Owed' if balance > 0 else ('😐 Even' if abs(balance) < 0.01 else '❌ Owes')
            })
        
        df_balances = pd.DataFrame(balance_data)
        st.dataframe(df_balances, use_container_width=True, hide_index=True)
        
        # Show settlement transactions
        st.subheader("Settlements Needed")
        if settlement_plan['settlements']:
            settlement_data = []
            for tx in settlement_plan['summary']['transactions']:
                settlement_data.append({
                    'From': tx['from'],
                    'To': tx['to'],
                    'Amount': f"${tx['amount']:.2f}"
                })
            
            df_settlements = pd.DataFrame(settlement_data)
            st.dataframe(df_settlements, use_container_width=True, hide_index=True)
            
            # Record settlements
            st.subheader("Record Settlements")
            with st.expander("📝 Mark Settlement as Recorded"):
                if settlement_plan['summary']['transactions']:
                    settlement_to_record = st.selectbox(
                        "Select settlement to record",
                        settlement_plan['summary']['transactions'],
                        format_func=lambda t: f"{t['from']} → {t['to']}: ${t['amount']:.2f}",
                        key="settlement_record_select"
                    )
                    
                    if st.button("Record Payment", key="record_payment_btn"):
                        # Record the transaction
                        tx = app.record_payment(
                            settlement_to_record['from_id'],
                            settlement_to_record['to_id'],
                            settlement_to_record['amount'],
                            "Settlement"
                        )
                        if tx:
                            st.success(f"✅ Recorded: {settlement_to_record['from']} paid ${settlement_to_record['amount']:.2f} to {settlement_to_record['to']}")
                            st.rerun()
                        else:
                            st.error("❌ Failed to record payment")
        else:
            st.info("✅ All balances are settled!")
        
        # Show group summary
        st.subheader("Group Summary")
        summary = app.get_group_summary(group.group_id)
        
        summary_col1, summary_col2, summary_col3 = st.columns(3)
        with summary_col1:
            st.metric("Total Members", summary['member_count'])
        with summary_col2:
            st.metric("Total Expenses", summary['total_expenses'])
        with summary_col3:
            st.metric("Total Amount", f"${summary['total_amount']:.2f}")
        
        # Show recorded transactions
        if app.transactions:
            st.subheader("Recorded Transactions")
            trans_data = []
            for trans_id, trans in app.transactions.items():
                from_user = app.get_user(trans.from_user)
                to_user = app.get_user(trans.to_user)
                from_name = from_user.name if from_user else f"User {trans.from_user}"
                to_name = to_user.name if to_user else f"User {trans.to_user}"
                trans_data.append({
                    'From': from_name,
                    'To': to_name,
                    'Amount': f"${trans.amount:.2f}",
                    'Type': trans.transaction_type,
                    'Status': '✅ Settled' if trans.is_settled else '⏳ Pending'
                })
            
            if trans_data:
                df_trans = pd.DataFrame(trans_data)
                st.dataframe(df_trans, use_container_width=True, hide_index=True)
    else:
        st.info("Create a group and add expenses to see settlements.")

st.markdown("---")
st.write("Built with ❤️ using Streamlit | Smart Expense Sharing System")
