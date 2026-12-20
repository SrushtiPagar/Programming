
import streamlit as st

st.title("Marvellous Infosystem")

st.header("Factor Calculator")

def find_Fac(n):
    factors = []

    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)

    return factors

no = st.number_input(
    "Enter number to find factors",
    min_value=1,
    value=1,
    step=1
)

if st.button("Find Factors"):
    st.success(f"Factors are: {find_Fac(no)}")
