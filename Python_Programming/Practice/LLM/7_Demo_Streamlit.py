import streamlit as st

st.title("Marvellous Infosystems")

st.header("Hello from Marvellous Infosystems")

st.subheader("Python Data Science batch")

st.write("Welcome to Python")
iValue = 3.13
st.write("Version : ",iValue)

sValue = "Guido Van Rassuo"
st.write("Creator : ",sValue)

st.text("Python with Automation")

st.markdown("**Data Science**")
st.markdown("**Deep Learning**")
st.markdown("**Generative AI**")

st.caption("Content by Marvellous Infosystems")

st.code("print('Hello World')",  language = "python")

st.latex(r"E = mc^2")

# Input Components

name = st.text_input("Enter Your Name")
st.write("Name: ",name)

message = st.text_area(   "Enter Your Message")
st.write(message)