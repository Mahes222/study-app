import streamlit as st

st.sidebar.markdown("### Select which one you want to study:")


if st.sidebar.checkbox("Programming"):
    selected_language = st.sidebar.selectbox(
        "Choose one language:",
        ("None", "Python", "C++", "Java")
    )


    if selected_language == "Python":
        st.title("Python Programming Study")


        if "dates" not in st.session_state:
            st.session_state.dates = {
    "2024-12-01": {
        "question_type": "text",
        "question": "What is the difference between a list and a tuple in Python?",
        "solution_type": "text",
        "solution": "A list is mutable (can be changed), whereas a tuple is immutable (cannot be changed). Lists use square brackets [], tuples use parentheses ()."
    },
    "2024-12-02": {
        "question_type": "text",
        "question": "Write a Python program to find the largest of three numbers.",
        "solution_type": "code",
        "solution": """
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

largest = max(a, b, c)
print("The largest number is:", largest)
"""
    },
    "2024-12-03": {
        "question_type": "text",
        "question": "Explain what a dictionary is in Python with an example.",
        "solution_type": "text",
        "solution": "A dictionary is a collection of key-value pairs. Example: `student = {'name': 'John', 'age': 20}`"
    },
    "2024-12-04": {
        "question_type": "text",
        "question": "Write a Python program to count the number of vowels in a string.",
        "solution_type": "code",
        "solution": """
string = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = sum(1 for char in string if char in vowels)
print("Number of vowels:", count)
"""
    },
    "2024-12-05": {
        "question_type": "image",
        "question": "img.jpeg",
        "solution_type": "code",
        "solution": """rows = 6

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()
"""
    }
}



        if "form" not in st.session_state:
            st.session_state.form = False


        if st.sidebar.button("Add New Date       ➕"):
            st.session_state.form = True

        if st.session_state.form:
            input_date = st.sidebar.date_input("Enter the Date")
            input_question_type = st.sidebar.selectbox("Select the Question type",options = ['text','image'])
            if input_question_type == "text":
                input_question = st.sidebar.text_input("Enter the Question")
            else:
                input_question = st.sidebar.text_input("Enter the Image path")
            input_solution_type = st.sidebar.selectbox("Select the Solution type",options = ['text','code'])
            input_solution = st.sidebar.text_input("Enter the Solution")
            submit = st.sidebar.button("submit")
            if submit:
                if input_date and input_solution and input_question:
                    st.session_state.dates[input_date] = {
                    "question_type": input_question_type,
                    "question": input_question,
                    "solution_type": input_solution_type,
                    "solution": input_solution
                    }
                    st.session_state.form = False
                    st.rerun()  
                else:
                    st.error(" Please fill in all fields!")


        date_format = list(st.session_state.dates.keys())


        if "selecteddate" not in st.session_state:
            st.session_state.selecteddate = date_format[0]

        if "previous_selecteddate" not in st.session_state:
            st.session_state.previous_selecteddate = st.session_state.selecteddate


        
        selected_date = st.sidebar.radio(
            "Select Date",
            options=date_format,
            index=date_format.index(st.session_state.selecteddate)
        )


        if selected_date != st.session_state.selecteddate:
            st.session_state.want_to_see_solution = False  
            st.session_state.expander_open_state = False   
            st.session_state.previous_selecteddate = st.session_state.selecteddate
            st.session_state.selecteddate = selected_date
            st.rerun()
        

        

        
        st.header(f" The date you selected is: {selected_date}")
        st.subheader(" Question of the Day:")


        if st.session_state.dates[selected_date]['question_type'] == "text":
            st.write(f"#### 1) {st.session_state.dates[selected_date]['question']}")
        elif st.session_state.dates[selected_date]['question_type'] == "image":
            st.image(st.session_state.dates[selected_date]['question'], caption="Question Image")


        
        want_to = st.checkbox("Do you want to see the solution?", key="want_to_see_solution")

        
        if want_to:
            with st.expander(" Show Solution", expanded=False):

                if st.session_state.dates[selected_date]['solution_type'] == "text":
                    st.write(st.session_state.dates[selected_date]['solution'])
                elif st.session_state.dates[selected_date]['solution_type'] == "code":
                    st.code(st.session_state.dates[selected_date]['solution'], language="python")


    
    elif selected_language == "C++":
        st.title(" C++ Programming Study")    


    elif selected_language == "Java":
        st.title(" Java Programming Study")


elif st.sidebar.checkbox("Aptitude"):
    st.title("Aptitude Study")