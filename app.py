import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Set page configuration
st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="🛡️",
    layout="wide"
)

# Load the model
@st.cache_resource
def load_model():
    try:
        model_data = joblib.load('model/fraud_model.pkl')
        return model_data
    except FileNotFoundError:
        st.error("Model file not found. Please ensure 'model/fraud_model.pkl' exists.")
        return None
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

def main():
    st.title("🛡️ Credit Card Fraud Detection System")
    st.markdown("""
    Welcome to the Fraud Detection System. Upload your transaction data (CSV) to identify potential fraudulent activities.
    """)

    # Load model data
    model_data = load_model()
    
    if model_data is None:
        return

    model = model_data['model']
    required_features = model_data['features']

    # File uploader
    uploaded_file = st.file_uploader("Upload Transaction Data (CSV)", type=['csv'])

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            
            # Validation: Check if required columns exist
            missing_cols = [col for col in required_features if col not in df.columns]
            
            if missing_cols:
                st.error(f"The uploaded file is missing the following required columns: {', '.join(missing_cols)}")
            else:
                st.success("File uploaded successfully! Running predictions...")
                
                # Prepare data for prediction
                X_input = df[required_features]
                
                # Predict
                predictions = model.predict(X_input)
                df['Prediction'] = predictions
                
                # Map prediction to label (assuming 1 is Fraud, 0 is Normal)
                df['Status'] = df['Prediction'].map({1: 'FRAUD', 0: 'Normal'})
                
                # Metrics
                total_transactions = len(df)
                fraud_count = df[df['Prediction'] == 1].shape[0]
                normal_count = total_transactions - fraud_count
                
                st.divider()
                
                # Display Metrics
                col1, col2, col3 = st.columns(3)
                col1.metric("Total Transactions", total_transactions)
                col2.metric("Normal Transactions", normal_count)
                col3.metric("Fraud Detected", fraud_count, delta_color="inverse")
                
                # Display Fraud Data
                if fraud_count > 0:
                    st.subheader("🚨 Fraudulent Transactions Detected")
                    st.dataframe(df[df['Prediction'] == 1].style.apply(lambda x: ['background-color: #ffcccc']*len(df.columns), axis=1))
                else:
                    st.subheader("✅ No Fraudulent Transactions Detected")
                    st.balloons()

                # Option to show all data
                with st.expander("View All Data"):
                    st.dataframe(df)

        except Exception as e:
            st.error(f"An error occurred while processing the file: {e}")

if __name__ == "__main__":
    main()
