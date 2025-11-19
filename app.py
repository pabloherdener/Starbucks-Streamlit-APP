# Import all libraries for the app
import streamlit as st
import pandas as pd
import plotly.express as px
# import matplotlib.pyplot as plt

# Set page title and icon
st.set_page_config(page_title="Starbucks Dataset Explorer", page_icon="☕🏢")

# Sidebar navigation (old)
# page = st.sidebar.selectbox("Select a Page", ["Home", "Data Overview", "Exploratory Data Analysis", "Extras"])

# Sidebar navigation
page = st.sidebar.selectbox("Select a Page", ["Home", "Data Overview", "Exploratory Data Analysis"])

# Load dataset
df = pd.read_csv('data/cleaned_starbucks.csv')

# Home Page
if page == "Home":
    st.title("📊 Starbucks Dataset Explorer")
    st.subheader("Welcome to our Starbucks dataset explorer app!")
    st.write("""
        This app provides an interactive platform to explore the Starbucks Cafe Dataset. 
        You can visualize the distribution of data, explore relationships between features of all the Beverages sold at the Store \n
        Use the sidebar to navigate through the sections.
    """)
    st.image('https://i.pinimg.com/736x/d8/20/d7/d820d7d7af35e3d282214f27e4fb432b.jpg', caption="Original Starbucks Cafe in Seattle, WA")


# Data Overview
elif page == "Data Overview":
    st.title("🔢 Data Overview")

    st.subheader("About the Data")
    st.write("""
        This Starbucks dataset is a cleaned version of the original one. 
        It contains the 240 variations of the Beverages sold at Starbucks. 
        For each Beverage Preparation, you can explore and group by all the nutritional information. \n
        This can be useful to determne which Beverage Preps are the heathier among the whole Starbucks offer.
    """)
    st.image('https://edge.dailyvoice.com/upload/Starbucks_at_Target_Dadeland_Station_54563108864.jpg?width=1280', caption="Starbucks at a Target store")

    # Dataset Display
    st.subheader("Quick Glance at the Data")
    if st.checkbox("Show DataFrame"):
        st.dataframe(df)
    

    # Shape of Dataset
    if st.checkbox("Show Shape of Data"):
        st.write(f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")

# Exploratory Data Analysis (EDA)
elif page == "Exploratory Data Analysis":
    st.title("📊 Exploratory Data Analysis (EDA)")

    st.subheader("Select the type of visualization you'd like to explore:")
    eda_type = st.multiselect(
        "Visualization Options",
        ['Histograms', 'Box Plots', 'Scatterplots', 'Count Plots'],
        default=[]
    )

    obj_cols = df.select_dtypes(include='object').columns.tolist()
    num_cols = df.select_dtypes(include='number').columns.tolist()

    # ----------------- Histograms -----------------
    if 'Histograms' in eda_type:
        st.subheader("Histograms - Visualizing Numerical Distributions")
        h_selected_col = st.selectbox(
            "Select a numerical column for the histogram:", num_cols, key='hist_col'
        )
        if h_selected_col:
            bins = st.slider("Number of bins", min_value=5, max_value=100, value=30, key='hist_bins')
            color_option = st.checkbox("Color by Beverage Category?", key='hist_color')
            chart_title = f"Distribution of {h_selected_col.replace('_',' ').title()}"
            fig = px.histogram(
                df, 
                x=h_selected_col, 
                nbins=bins, 
                color='Beverage_category' if color_option else None, 
                barmode='overlay' if color_option else None,
                title=chart_title
            )
            st.plotly_chart(fig)
            st.dataframe(df[h_selected_col].describe())

    # ----------------- Box Plots -----------------
    if 'Box Plots' in eda_type:
        st.subheader("Box Plots - Visualizing Numerical Distributions")
        b_selected_col = st.selectbox(
            "Select a numerical column for the box plot:", num_cols, key='box_col'
        )
        if b_selected_col:
            chart_title = f"Box Plot of {b_selected_col.replace('_',' ').title()} by Beverage Category"
            fig = px.box(
                df, 
                x='Beverage_category', 
                y=b_selected_col, 
                color='Beverage_category', 
                title=chart_title
            )
            st.plotly_chart(fig)
            st.dataframe(df.groupby('Beverage_category')[b_selected_col].describe())

    # ----------------- Scatterplots -----------------
    if 'Scatterplots' in eda_type:
        st.subheader("Scatterplots - Visualizing Relationships")
        selected_col_x = st.selectbox("Select x-axis variable:", num_cols, key='scatter_x')
        selected_col_y = st.selectbox("Select y-axis variable:", num_cols, key='scatter_y')
        size_option = st.selectbox("Optional: Select column for marker size (or None):", [None]+num_cols, key='scatter_size')
        if selected_col_x and selected_col_y:
            chart_title = f"{selected_col_x.replace('_',' ').title()} vs {selected_col_y.replace('_',' ').title()}"
            fig = px.scatter(
                df, 
                x=selected_col_x, 
                y=selected_col_y, 
                color='Beverage_category', 
                size=size_option if size_option else None,
                title=chart_title
            )
            st.plotly_chart(fig)

    # ----------------- Count Plots -----------------
    
    # Mapping for nicer display
    col_display_names = {col: col.replace('_', ' ').title() for col in obj_cols}
    
    if 'Count Plots' in eda_type:
        st.subheader("Count Plots - Visualizing Categorical Distributions")

    # Display selectbox with nicer names, but store the original column
        selected_display_col = st.selectbox(
            "Select a categorical variable:",
            options=list(col_display_names.values()),
            key='count_col'
        )

    # Get original column name from display name
        selected_col = [k for k, v in col_display_names.items() if v == selected_display_col][0]

        stacked_option = st.checkbox("Stack bars by Beverage Category?", value=True, key='count_stack')
        if selected_col:
            chart_title = f"Distribution of {selected_display_col}"  # Use nicer name in title
            
            # Calculate dynamic height based on number of unique categories
            n_categories = df[selected_col].nunique()
            plot_height = max(500, n_categories * 20)  # Minimum 500, add 20 pixels per category
            
            
            fig = px.histogram(
                df,
                x=selected_col,
                color='Beverage_category',
                barmode='stack' if stacked_option else 'group',
                title=chart_title,
                labels={selected_col: selected_display_col},  # Use nicer label on x-axis
                height=plot_height
            )
            st.plotly_chart(fig)
