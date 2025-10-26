import pandas as pd

def load_and_clean_data(path='data/emissions.csv'):
    df = pd.read_csv(path)
    df = df.sort_values(['country', 'year'])
    df['co2_t1'] = df.groupby('country')['co2_emissions'].shift(1)
    df['co2_t2'] = df.groupby('country')['co2_emissions'].shift(2)
    df = df.dropna(subset=['co2_t1', 'co2_t2'])
    df = df.fillna(df.median(numeric_only=True))
    return df

if __name__ == "__main__":
    df = load_and_clean_data()
    print("✅ Data loaded:", df.shape)
