
import streamlit as st
import pandas as pd

from data_preprocessing import load_data
from model_training import train_model
from recommendation import recommend_laptops



# Add a heading with a laptop emoji
st.title("💻 Laptop Recommendation")


import streamlit as st
import pandas as pd
from data_preprocessing import load_data
from model_training import train_model
from recommendation import recommend_laptops





# Load original data for sidebar inputs
df_raw = pd.read_csv("laptops.csv")


# Create tabs for charts and data table only
tab1, tab2, tab3 = st.tabs([
    "Brand Distribution 💻", 
    "Price Distribution by Brand 💰",
    "Data Table 📋"
])

with tab1:
    st.markdown("### Brand Distribution in Our Database 💻")
    brand_counts = df_raw['Brand'].value_counts()
    st.bar_chart(brand_counts)

with tab2:
    st.markdown("### Price Distribution by Brand 💰")
    import matplotlib.pyplot as plt
    df_raw['Price'] = pd.to_numeric(df_raw['Price'], errors='coerce')
    avg_price = df_raw.groupby('Brand')['Price'].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10,5))
    bars = ax.bar(avg_price.index, avg_price, color='skyblue')
    ax.set_xlabel('Brand', fontsize=12)
    ax.set_ylabel('Average Price', fontsize=12)
    ax.set_title('Average Laptop Price by Brand', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:,.0f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 5), textcoords="offset points",
                    ha='center', va='bottom', fontsize=8, rotation=90)
    st.pyplot(fig)

with tab3:
    st.markdown("### Data Table 📋")
    st.dataframe(df_raw)

# Load encoded data for model training
df_encoded = load_data("laptops.csv")
model = train_model(df_encoded)

# Example user input fields (customize as needed)
st.sidebar.header("Your Preferences")
brand_options = ["All"] + list(df_raw['Brand'].unique())
ram_options = ["All"] + list(df_raw['RAM'].unique())
storage_options = ["All"] + list(df_raw['Storage'].unique())
processor_options = ["All"] + list(df_raw['Processor'].unique())
screen_length_options = ["All"] + list(sorted(df_raw['ScreenLength'].unique()))
category_options = ["All"] + list(df_raw['Category'].unique())
brand = st.sidebar.selectbox("Brand", brand_options)
ram = st.sidebar.selectbox("RAM", ram_options)
storage = st.sidebar.selectbox("Storage", storage_options)
processor = st.sidebar.selectbox("Processor", processor_options)
screen_length = st.sidebar.selectbox("Screen Length (inches)", screen_length_options)
category = st.sidebar.selectbox("Category", category_options)
df_raw['Price'] = pd.to_numeric(df_raw['Price'], errors='coerce')
price_min, price_max = int(df_raw['Price'].min()), int(df_raw['Price'].max())
price_range = st.sidebar.slider("Price Range (INR)", price_min, price_max, (price_min, price_max), step=5000)

user_input = {
    'Brand': brand,
    'RAM': ram,
    'Storage': storage,
    'Processor': processor,
    'ScreenLength': screen_length,
    'Category': category,
    'PriceMin': price_range[0],
    'PriceMax': price_range[1]
}

if st.button("Recommend Laptops"):
    filtered = df_raw.copy()
    if brand != "All":
        filtered = filtered[filtered['Brand'] == brand]
    # ...existing code...
    st.write("Top Recommendations 💻:")
    if ram != "All":
        filtered = filtered[filtered['RAM'] == ram]
    if storage != "All":
        filtered = filtered[filtered['Storage'] == storage]
    if processor != "All":
        filtered = filtered[filtered['Processor'] == processor]
    if screen_length != "All":
        filtered = filtered[filtered['ScreenLength'] == screen_length]
    if category != "All":
        filtered = filtered[filtered['Category'] == category]
    filtered = filtered[(filtered['Price'] >= price_range[0]) & (filtered['Price'] <= price_range[1])]
    results = filtered.head(5)
    st.write("Top Recommendations:")
    st.dataframe(results)
