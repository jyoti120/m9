import streamlit as st

st.title("📈 Forecasting App (No External Libraries)")

st.write("Enter monthly price values separated by commas.")
data_input = st.text_area("Example: 100, 105, 110, 108, 112, 118")

months = st.number_input("Number of months to forecast", min_value=1, max_value=24, value=6)

if st.button("Generate Forecast"):
    if data_input.strip() == "":
        st.error("Please enter values first.")
    else:
        try:
            # Convert input values to list of numbers
            values = [float(x.strip()) for x in data_input.split(",")]

            # Simple forecasting using moving average
            average = sum(values) / len(values)
            forecast = [round(average, 2)] * months

            st.subheader("🔹 Input Data")
            st.write(values)

            st.subheader("🔹 Forecast Output")
            st.write(forecast)

            st.success("Forecast completed successfully!")

        except:
            st.error("Invalid input. Please enter only numbers separated by commas.")
