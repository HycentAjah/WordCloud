import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import streamlit as st
from collections import Counter
import seaborn as sns

# Custom CSS for styling
def load_custom_css():
    st.markdown("""
    <style>
    /* Main title styling */
    .main-title {
        text-align: center;
        color: #ffffff !important;
        background: linear-gradient(135deg, #eb1700 0%, #ff5a3d 100%);
        font-size: 2.5rem;
        font-weight: 600;
        padding: 2rem;
        margin-bottom: 2rem;
        letter-spacing: -0.5px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(235, 23, 0, 0.15);
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        color: #ffffff;
        padding: 1rem 2rem;
        border-radius: 8px;
        margin: 2rem 0 1rem 0;
        font-size: 1.3rem;
        font-weight: 600;
        text-align: left;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Metric cards */
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        border-left: 3px solid #eb1700;
    }
    
    /* Word cloud container */
    .wordcloud-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    

    </style>
    """, unsafe_allow_html=True)

# Load incident data
@st.cache_data
def load_incident_data():
    data = {
        'Week': ['Week 1', 'Week 1', 'Week 1', 'Week 1', 'Week 1', 'Week 1',
                 'Week 2', 'Week 2', 'Week 2', 'Week 2', 'Week 2', 'Week 2',
                 'Week 3', 'Week 3', 'Week 3', 'Week 3', 'Week 3', 'Week 3',
                 'Week 4', 'Week 4', 'Week 4', 'Week 4', 'Week 4', 'Week 4'],
        'Audience': ['Dasher', 'Dasher', 'Consumer', 'Consumer', 'Merchant', 'Merchant',
                     'Dasher', 'Dasher', 'Consumer', 'Consumer', 'Merchant', 'Merchant',
                     'Dasher', 'Dasher', 'Consumer', 'Consumer', 'Merchant', 'Merchant',
                     'Dasher', 'Dasher', 'Consumer', 'Consumer', 'Merchant', 'Merchant'],
        'Role': ['Aggressor', 'Victim', 'Aggressor', 'Victim', 'Aggressor', 'Victim',
                 'Aggressor', 'Victim', 'Aggressor', 'Victim', 'Aggressor', 'Victim',
                 'Aggressor', 'Victim', 'Aggressor', 'Victim', 'Aggressor', 'Victim',
                 'Aggressor', 'Victim', 'Aggressor', 'Victim', 'Aggressor', 'Victim'],
        'Weekly_Incidents': [140, 170, 85, 70, 35, 45,
                            165, 190, 110, 80, 40, 55,
                            155, 210, 95, 90, 50, 60,
                            120, 160, 80, 75, 45, 50],
        'Top_Incident_Types': [
            'Unsafe driving, tip harassment, verbal harassment (arguments)',
            'Intoxicated customer, verbal harassment (arguments)',
            'Verbal harassment (arguments), food safety complaint',
            'Verbal harassment (arguments)',
            'Verbal harassment (arguments)',
            'Unsafe driving, property damage',
            'Unsafe driving, theft, property damage',
            'Intoxicated customer, physical assault',
            'Verbal harassment (arguments), intoxicated dasher',
            'Verbal harassment (arguments), physical assault',
            'Verbal harassment (arguments), physical assault',
            'Verbal harassment (arguments), property damage, intoxicated',
            'Tip harassment, verbal harassment (arguments), unsafe driving',
            'Physical assault, intoxicated customer',
            'Verbal harassment (arguments), food safety complaint',
            'Physical assault, verbal harassment (arguments)',
            'Verbal harassment (arguments), physical assault',
            'Unsafe driving, verbal harassment (arguments), theft',
            'Unsafe driving, accident (falling at drop-off), tip harassment',
            'Verbal harassment (arguments), physical assault',
            'Intoxicated dasher, verbal harassment (arguments)',
            'Verbal harassment (arguments), food safety',
            'Verbal harassment (arguments)',
            'Property damage, intoxicated dasher, physical assault'
        ]
    }
    return pd.DataFrame(data)

# Create Interactive Word Cloud
def create_wordcloud(text_list, title, colormap='viridis'):
    text = " ".join(text_list)
    wordcloud = WordCloud(
        width=1200, 
        height=500, 
        background_color='white',
        colormap=colormap,
        max_words=100,
        relative_scaling=0.5,
        min_font_size=10,
        collocations=False
    ).generate(text)
    
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(title, fontsize=20, fontweight='600', pad=20, color='#2c3e50')
    
    return fig

# Generate word frequency data
def get_word_frequencies(text_list, top_n=15):
    text = " ".join(text_list).lower()
    # Remove common words and punctuation
    stop_words = {'and', 'the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with'}
    words = text.replace('(', '').replace(')', '').replace(',', '').split()
    words = [word for word in words if len(word) > 3 and word not in stop_words]
    word_counts = Counter(words)
    return dict(word_counts.most_common(top_n))

# Create bar chart for top words
def create_word_frequency_chart(word_freq, title, color='#5dade2'):
    words = list(word_freq.keys())
    frequencies = list(word_freq.values())
    
    fig, ax = plt.subplots(figsize=(10, 8))
    bars = ax.barh(words, frequencies, color=color, alpha=0.85, edgecolor='#34495e', linewidth=1)
    
    # Add value labels on bars
    for bar, freq in zip(bars, frequencies):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
                str(freq), ha='left', va='center', fontweight='500', fontsize=10)
    
    ax.set_xlabel('Frequency', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_ylabel('Incident Terms', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_title(title, fontweight='600', fontsize=14, pad=20, color='#2c3e50')
    ax.grid(axis='x', alpha=0.2, linestyle='-', linewidth=0.5)
    
    # Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#bdc3c7')
    ax.spines['bottom'].set_color('#bdc3c7')
    
    plt.tight_layout()
    return fig

# Create incident trends chart
def create_incident_trends(df):
    weekly_totals = df.groupby('Week')['Weekly_Incidents'].sum().reset_index()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(weekly_totals['Week'], weekly_totals['Weekly_Incidents'], 
            marker='o', linewidth=2.5, markersize=9, color='#3498db')
    ax.fill_between(range(len(weekly_totals)), weekly_totals['Weekly_Incidents'], 
                     alpha=0.2, color='#5dade2')
    
    ax.set_xlabel('Week', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_ylabel('Total Incidents', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_title('Weekly Incident Trends', fontweight='600', fontsize=14, pad=20, color='#2c3e50')
    ax.grid(alpha=0.2, linestyle='-', linewidth=0.5)
    
    # Add value labels
    for i, (week, count) in enumerate(zip(weekly_totals['Week'], weekly_totals['Weekly_Incidents'])):
        ax.text(i, count + 10, str(count), ha='center', fontweight='500', fontsize=10)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#bdc3c7')
    ax.spines['bottom'].set_color('#bdc3c7')
    
    plt.tight_layout()
    return fig

# Create audience breakdown chart
def create_audience_breakdown(df, role_filter, title):
    role_df = df[df['Role'] == role_filter]
    audience_totals = role_df.groupby('Audience')['Weekly_Incidents'].sum().reset_index()
    audience_totals = audience_totals.sort_values('Weekly_Incidents', ascending=True)
    
    fig, ax = plt.subplots(figsize=(6, 5))
    bars = ax.barh(audience_totals['Audience'], audience_totals['Weekly_Incidents'], 
                   color=['#3498db', '#2ecc71', '#e74c3c'], alpha=0.85, edgecolor='#34495e', linewidth=1)
    
    # Add value labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 5, bar.get_y() + bar.get_height()/2,
                f'{int(width)}', ha='left', va='center', fontweight='500', fontsize=11)
    
    ax.set_xlabel('Total Incidents', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_ylabel('Audience', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_title(title, fontweight='600', fontsize=14, pad=20, color='#2c3e50')
    ax.grid(axis='x', alpha=0.2, linestyle='-', linewidth=0.5)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#bdc3c7')
    ax.spines['bottom'].set_color('#bdc3c7')
    
    plt.tight_layout()
    return fig

# Create role comparison chart
def create_role_comparison(df):
    role_totals = df.groupby('Role')['Weekly_Incidents'].sum().reset_index()
    
    fig, ax = plt.subplots(figsize=(6, 5))
    bars = ax.bar(role_totals['Role'], role_totals['Weekly_Incidents'], 
                  color=['#3498db', '#95a5a6'], alpha=0.85, edgecolor='#34495e', linewidth=1)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 10,
                f'{int(height)}', ha='center', va='bottom', fontweight='500', fontsize=11)
    
    ax.set_ylabel('Total Incidents', fontweight='600', fontsize=12, color='#2c3e50')
    ax.set_title('Incidents by Role: Aggressor vs Victim', fontweight='600', 
                 fontsize=14, pad=20, color='#2c3e50')
    ax.grid(axis='y', alpha=0.2, linestyle='-', linewidth=0.5)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#bdc3c7')
    ax.spines['bottom'].set_color('#bdc3c7')
    
    plt.tight_layout()
    return fig

# Main Dashboard Function
def render_dashboard():
    # Page configuration
    st.set_page_config(
        page_title="Incident Reports Analytics Dashboard", 
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Load custom CSS
    load_custom_css()
    
    # Main title
    st.markdown('<h1 class="main-title">Incident Reports Analytics Dashboard</h1>', 
                unsafe_allow_html=True)
    
    # Load data
    df = load_incident_data()
    
    # Sidebar filters
    st.sidebar.header("Filters")
    
    selected_weeks = st.sidebar.multiselect(
        "Select Week(s)",
        options=df['Week'].unique(),
        default=df['Week'].unique()
    )
    
    selected_audiences = st.sidebar.multiselect(
        "Select Audience(s)",
        options=df['Audience'].unique(),
        default=df['Audience'].unique()
    )
    
    selected_roles = st.sidebar.multiselect(
        "Select Role(s)",
        options=df['Role'].unique(),
        default=df['Role'].unique()
    )
    
    # Filter data
    filtered_df = df[
        (df['Week'].isin(selected_weeks)) &
        (df['Audience'].isin(selected_audiences)) &
        (df['Role'].isin(selected_roles))
    ]
    
    # Key metrics
    st.markdown('<div class="section-header">Key Metrics</div>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_incidents = filtered_df['Weekly_Incidents'].sum()
        st.metric("Total Incidents", f"{total_incidents:,}")
    
    with col2:
        avg_incidents = filtered_df['Weekly_Incidents'].mean()
        st.metric("Avg Weekly Incidents", f"{avg_incidents:.1f}")
    
    with col3:
        unique_types = len(filtered_df['Top_Incident_Types'].unique())
        st.metric("Unique Incident Types", unique_types)
    
    with col4:
        max_week = filtered_df.groupby('Week')['Weekly_Incidents'].sum().idxmax()
        st.metric("Highest Week", max_week)
    
    # Section 1: Overall Word Cloud Analysis
    st.markdown('<div class="section-header">Word Cloud & Incident Trends</div>', 
                unsafe_allow_html=True)
    
    all_incidents = filtered_df['Top_Incident_Types'].tolist()
    
    col1, col2 = st.columns(2)
    
    with col1:
        overall_wordcloud = create_wordcloud(all_incidents, "All Incident Types Word Cloud", 'Reds')
        st.pyplot(overall_wordcloud)
    
    with col2:
        trends_chart = create_incident_trends(filtered_df)
        st.pyplot(trends_chart)
    
    # Section separator
    st.markdown("---")
    
    # Section 2: Trends and Comparisons
    st.markdown('<div class="section-header">Incident Breakdown</div>', 
                unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        role_chart = create_role_comparison(filtered_df)
        st.pyplot(role_chart)
    
    with col2:
        aggressor_chart = create_audience_breakdown(filtered_df, 'Aggressor', 'Incidents by Aggressor (Audience)')
        st.pyplot(aggressor_chart)
    
    with col3:
        victim_chart = create_audience_breakdown(filtered_df, 'Victim', 'Incidents by Victim (Audience)')
        st.pyplot(victim_chart)
    
    # Section separator
    st.markdown("---")
    
    # Raw Data Table
    with st.expander("View Raw Incident Data"):
        st.dataframe(filtered_df, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666; padding: 2rem;'>"
        "Incident Reports Dashboard | Built with Streamlit | Data updates based on filters"
        "</div>", 
        unsafe_allow_html=True
    )

# Run the dashboard
if __name__ == "__main__":
    render_dashboard()