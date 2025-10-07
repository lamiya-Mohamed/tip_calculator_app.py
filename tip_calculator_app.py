import streamlit as st

# عنوان التطبيق
st.title("💰 Tip Calculator")

# وصف بسيط
st.write("احسب فاتورتك بسهولة مع البقشيش، واعرف كل شخص هيدفع كام!")

# إدخالات المستخدم
bill = st.number_input("💵 What is the total bill?", min_value=0.0, format="%.2f")
tip = st.slider("💡 How much tip would you like to give?", 0, 30, 10)
people = st.number_input("👥 How many people to split the bill?", min_value=1, step=1)

# حساب
if bill > 0 and people > 0:
    tip_percentage = tip / 100
    total_bill = bill + (bill * tip_percentage)
    bill_per_person = total_bill / people
    final_bill = round(bill_per_person, 2)

    st.success(f"Each person should pay: **${final_bill}**")
else:
    st.info("Please enter the bill amount and number of people to calculate.")
