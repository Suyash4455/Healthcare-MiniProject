import pandas as pd

def extract(file_path):
    return pd.read_csv(file_path)

def transform(df):
    # Convert AdmissionDate to datetime
    df['AdmissionDate'] = pd.to_datetime(df['AdmissionDate'])
    # Fill missing values if any
    df.fillna(method='ffill', inplace=True)
    return df

def load(df, output_path):
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")

if __name__ == "__main__":
    input_file = "data/patients_data.csv"
    output_file = "data/cleaned_patients_data.csv"
    df = extract(input_file)
    df = transform(df)
    load(df, output_file)
