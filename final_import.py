import pandas as pd
from sqlalchemy import create_engine

# 1. Database Connection (Update with your actual pgAdmin password)
engine = create_engine('postgresql://postgres:saikumar1902@localhost:5432/hyd_real_estate')

try:
    # 2. Since the file is in your project folder, just use the filename
    # Make sure this matches the name of the file you just pasted!
    df = pd.read_csv('Hyderabad.csv')

    # 3. Clean Column Names (Standard practice for Data Analysts)
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]

    # 4. Push to PostgreSQL
    df.to_sql('fact_listings', engine, if_exists='replace', index=False)

    print("✅ SUCCESS: Data is now in your pgAdmin database!")
    print(f"Imported {len(df)} rows.")

except FileNotFoundError:
    print("❌ Error: I can't find 'Hyderabad.csv' in your PyCharm folder. Did you paste it there?")
except Exception as e:
    print(f"❌ An error occurred: {e}")