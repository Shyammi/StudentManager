import streamlit as st  # type: ignore[import-not-found]

def main():
    st.title("My Streamlit App")
    st.write("Welcome to my Streamlit application!")

    # Add more functionality here
    user_input = st.text_input("Enter some text:")
    number_input = st.number_input("Enter your age:", min_value=0, max_value=100)

    if st.button("Submit"):
        if user_input:
            st.write(f"You name: {user_input}")
        if number_input:
            st.write(f"You age: {number_input}")

if __name__ == "__main__":
    main()
    