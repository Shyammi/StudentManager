import streamlit as st  # type: ignore

def main():
    st.title("BMI Calculator")
    st.write("Welcome to the BMI Calculator!")

    # Add more functionality here
    height = st.number_input("Enter your height (cm):", min_value=0.0, step=0.1)
    weight = st.number_input("Enter your weight (kg):", min_value=0.0, step=0.1)

    if st.button("Calculate BMI"):
        if height > 0 and weight > 0:
            bmi = (weight / (height * height)*10000)
            st.write(f"Your BMI is: {round(bmi, 2)}")
            if bmi < 18.5:
                st.warning("You are underweight.")
            elif 18.5 <= bmi < 25:
                st.success("You have a normal weight.")
            elif 25 <= bmi < 30:
                st.warning("You are overweight.")
            else:
                st.error("You are obese.")
        else:
            st.write("Please enter valid height and weight values.")


if __name__ == "__main__":
    main()
  


