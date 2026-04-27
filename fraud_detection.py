import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load('fraud_detection_pipeline.pkl')

# App title
st.title('Fraud Detection Prediction App')
st.markdown('Please enter the transaction details and click the predict button')
st.divider()

# User inputs
transaction_type = st.selectbox('Transaction Type', ['PAYMENT', 'TRANSFER', 'CASH_OUT', 'DEPOSIT'])

# Use floats consistently
amount = st.number_input("AMOUNT", min_value=0.0, value=100.0)
oldbalanceOrg = st.number_input('Old Balance (Sender)', min_value=0.0, value=10000.0)
newbalanceOrig = st.number_input('New Balance (Sender)', min_value=0.0, value=9000.0)
oldbalanceDest = st.number_input('Old Balance (Receiver)', min_value=0.0, value=0.0)
newbalanceDest = st.number_input('New Balance (Receiver)', min_value=0.0, value=0.0)  # lowercase n

# Prediction button
if st.button('Predict'):
    # Prepare input data as a DataFrame
    input_data = pd.DataFrame([{
        'type': transaction_type,
        'amount': amount,
        'oldbalanceOrg': oldbalanceOrg,
        'newbalanceOrig': newbalanceOrig,
        'oldbalanceDest': oldbalanceDest,
        'newbalanceDest': newbalanceDest  # match pipeline column name
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Show prediction
    st.subheader(f"Prediction: {int(prediction)}")
    if prediction == 1:
        st.error('This Transaction Can Be Fraud')
    else:
        st.success("This Transaction Looks Like It's Not A Fraud")



#streamlit run fraud_detection.py