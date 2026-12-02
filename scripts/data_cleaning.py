
import pandas as pd

def clean_data(input_file, output_file):
    df = pd.read_csv(input_file)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Convert date columns
    date_columns = ['transaction_date', 'delivery_date', 'return_date']
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    # Normalize boolean columns
    df['return_flag'] = df['return_flag'].astype(bool)
    df['has_reviews'] = df['has_reviews'].astype(bool)
    df['loyalty_member'] = df['loyalty_member'].map({
        'Yes': True,
        'No': False
    })

    # Standardize text columns
    text_columns = df.select_dtypes(include=['object']).columns
    for col in text_columns:
        df[col] = df[col].str.strip()

    # Export cleaned dataset
    df.to_csv(output_file, index=False)

    print("Cleaning completed successfully!")
    print("Final shape:", df.shape)
    print("Duplicate rows:", df.duplicated().sum())

if __name__ == "__main__":
    clean_data(
        "ecommerce-transactions-raw.csv",
        "cleaned_ecommerce_transactions.csv"
    )
