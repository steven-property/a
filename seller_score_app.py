
import streamlit as st
import pandas as pd

# Title and instructions
st.title("🏡 Seller Score Dashboard")
st.markdown("""
Use the filters below to explore properties by their likelihood to sell.
Upload a combined CSV with the columns:
`Street Address`, `Suburb`, `Seller Score`, `Years Since Sale`, `AVM Growth %`, `Building Age (Years)`, etc.
""")

# Upload CSV file
uploaded_file = st.file_uploader("📤 Upload your Seller Score CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Sidebar filters
    st.sidebar.header("🔍 Filters")

    # Suburb filter
    if 'Suburb' in df.columns:
        selected_suburb = st.sidebar.multiselect(
            "Filter by Suburb",
            options=df['Suburb'].dropna().unique(),
            default=df['Suburb'].dropna().unique()
        )
        df = df[df['Suburb'].isin(selected_suburb)]

    # Seller Score slider
    score_range = st.sidebar.slider(
        "Minimum Seller Score", 0.0, 100.0, (70.0, 100.0), step=0.5
    )
    df = df[df['Seller Score'].between(score_range[0], score_range[1])]

    # Sort option
    sort_option = st.sidebar.selectbox(
        "Sort by",
        options=['Seller Score', 'Years Since Sale', 'AVM Growth %', 'Building Age (Years)'],
        index=0
    )
    df = df.sort_values(by=sort_option, ascending=False)

    # Show results
    st.markdown(f"### 🏘️ {len(df)} Properties Matching Criteria")
    st.dataframe(df[['Street Address', 'Suburb', 'Seller Score', 'Years Since Sale', 'AVM Growth %', 'Building Age (Years)']])

    # Download filtered data
    csv_download = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Filtered CSV", data=csv_download, file_name="filtered_seller_scores.csv", mime="text/csv")

else:
    st.info("Upload a CSV file to begin.")
