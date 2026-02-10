import streamlit as st

st.title("Малка програма с въпроси")

# Въпрос 1 – да / не
st.header("1. Въпрос")
answer_python = st.radio(
    "Обичаш ли Python?",
    ("да", "не")
)

if answer_python == "да":
    st.write("Супер!")
else:
    st.write("Ще го харесаш!")

# Въпрос 2 – число
st.header("2. Проверка на число")
number = st.number_input("Въведи число")

if number > 10:
    st.write("Голямо число")
else:
    st.write("Малко число")

# Въпрос 3 – мини тест
st.header("3. Мини тест")
answer_test = st.number_input("Колко е 5 × 5?", step=1)

if st.button("Провери"):
    if answer_test == 25:
        st.success("Вярно!")
    else:
        st.error("Грешно!")
