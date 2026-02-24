import streamlit as st
import functions
st.title("Todo Web")
st.subheader("Todo Web Application")
st.write("To app to maintain your daily todo's")
todos = functions.read_todo()
def add_todo():
    todo1 = st.session_state["new_todo"] + "\n"
    todos.append(todo1)
    functions.write_todo(todos)
    st.session_state["new_todo"] = ""
for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todo(todos)
        del st.session_state[todo]
        st.rerun()
st.text_input(label="Enter a todo", placeholder="Todo", on_change=add_todo, key="new_todo")
# st.session_state