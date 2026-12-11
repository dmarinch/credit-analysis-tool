
import streamlit as st

st.title("Credit Analysis Tool")

debt = st.number_input("Total Debt ($m)", value=500.0)
cash = st.number_input("Cash ($m)", value=100.0)
ebitda = st.number_input("EBITDA ($m)", value=150.0)

net_debt = debt - cash

st.metric("Net Debt", f"${net_debt:,.1f}m")

if ebitda > 0:
    leverage = net_debt / ebitda
    st.metric("Net Leverage", f"{leverage:.2f}x")
else:
    st.warning("EBITDA must be positive")
