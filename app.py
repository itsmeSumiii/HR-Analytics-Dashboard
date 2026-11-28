import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.io as pio

# Page Configuration
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom Plotly Chart Theme
pio.templates["hr_theme"] = pio.templates["plotly_dark"]

pio.templates["hr_theme"].layout.update(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font=dict(
        color="#E2E8F0",
        family="Arial",
        size=12
    ),
    title_font=dict(
        color="#F8FAFC",
        size=16
    ),
    xaxis=dict(
        gridcolor="#334155",
        zerolinecolor="#475569"
    ),
    yaxis=dict(
        gridcolor="#334155",
        zerolinecolor="#475569"
    )
)

px.defaults.template = "hr_theme"
px.defaults.height = 380    

# Load Dataset
df = pd.read_csv("HR_Employee.csv")

# Custom Dashboard Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0F172A;
    color: #F8FAFC;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Main Title */
h1 {
    color: #F8FAFC;
    font-size: 34px !important;
    font-weight: 700;
}

/* Section Headings */
h2, h3, h4 {
    color: #E2E8F0;
}

/* KPI Cards */
div[data-testid="stMetric"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 12px;
}

/* KPI Labels */
div[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

/* KPI Values */
div[data-testid="stMetricValue"] {
    color: #2DD4BF;
    font-weight: 700;
}

/* Dividers */
hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)

# Load Dataset
df = pd.read_csv("HR_Employee.csv")
# Department Filter
st.sidebar.header("Dashboard Filters")

departments = st.sidebar.multiselect(
    "Select Department",
    options=df['Department'].unique(),
    default=df['Department'].unique()
)

df = df[df['Department'].isin(departments)].copy()
job_roles = st.sidebar.multiselect(
    "Select Job Role",
    options=df['JobRole'].unique(),
    default=df['JobRole'].unique()
)

df = df[df['JobRole'].isin(job_roles)].copy()

# Dashboard Title
st.markdown("""
<div style="padding: 10px 0 20px 0;">
    <h1 style="font-size: 36px; color: #2DD4BF;">
        HR ANALYTICS DASHBOARD
    </h1>
    <p style="font-size: 16px; color: #CBD5E1;">
        Employee Workforce | Attrition | Salary | Satisfaction
    </p>
</div>
""", unsafe_allow_html=True)

# Calculate KPIs
total_employees = len(df)
attrition_count = (df['Attrition'] == 'Yes').sum()
attrition_rate = (attrition_count / total_employees) * 100
avg_salary = df['MonthlyIncome'].mean()


# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👥 Total Employees", f"{total_employees:,}")

with col2:
    st.metric("📉 Employees Left", f"{attrition_count:,}")

with col3:
    st.metric("📊 Attrition Rate", f"{attrition_rate:.2f}%")

with col4:
    st.metric("💰 Average Monthly Income", f"₹{avg_salary:,.0f}")


# Attrition Insights
st.divider()
st.markdown(
    "<h2 style='color:#2DD4BF;'>Employee Attrition Insights</h2>",
    unsafe_allow_html=True
)

# Department-wise Attrition
department_attrition = pd.crosstab(
    df['Department'],
    df['Attrition'],
    normalize='index'
) * 100

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Attrition by Department")
    fig1 = px.bar(department_attrition.reset_index(),
    x='Department',
    y='Yes',
    color='Department',
    color_discrete_sequence=['#2DD4BF', '#60A5FA', '#A78BFA'],
    title='Attrition Rate by Department'
)

    st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})

# Overtime-wise Attrition
overtime_attrition = pd.crosstab(
    df['OverTime'],
    df['Attrition'],
    normalize='index'
) * 100

with col2:
    st.markdown("#### Attrition by Overtime")

    fig2 = px.pie(overtime_attrition.reset_index(),
        names='OverTime',
        values='Yes',
        hole=0.55,
        color_discrete_map={
             'No': '#2DD4BF',
             'Yes': '#FB923C'
    },
        title='Attrition Rate by Overtime'
    )

    fig2.update_traces(
        textinfo='label+percent',
        textposition='inside'
    )

    fig2.update_layout(
        showlegend=True
    )

    st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})

    # Job Role Attrition
role_attrition = pd.crosstab(
    df['JobRole'],
    df['Attrition'],
    normalize='index'
) * 100

st.divider()
st.subheader("Attrition by Job Role")

fig3 = px.bar(
    role_attrition.reset_index(),
    x='Yes',
    y='JobRole',
    orientation='h',
    color='Yes',
    color_continuous_scale=['#1E3A8A', '#2DD4BF'],
    title='Attrition Rate by Job Role',
    text_auto='.1f'
)

fig3.update_layout(
    xaxis_title='Attrition Rate (%)',
    yaxis_title='Job Role',
    showlegend=False
)

st.plotly_chart(fig3, use_container_width=True, config={'displayModeBar': False})

# Employee Age Distribution

st.divider()
st.markdown(
    "<h2 style='color:#2DD4BF;'>Workforce Demographics</h2>",
    unsafe_allow_html=True
)

fig4 = px.histogram(
    df,
    x='Age',
    nbins=15,
    title='Employee Age Distribution',
    color_discrete_sequence=['#2DD4BF']
)

fig4.update_layout(
    xaxis_title='Employee Age',
    yaxis_title='Number of Employees'
)

st.plotly_chart(fig4, use_container_width=True, config={'displayModeBar': False})

# Average Monthly Salary by Department

salary_data = df.groupby('Department', as_index=False)['MonthlyIncome'].mean()

fig5 = px.bar(
    salary_data,
    x='Department',
    y='MonthlyIncome',
    color='Department',
    color_discrete_sequence=['#2DD4BF', '#60A5FA', '#A78BFA'],
    title='Average Monthly Salary by Department',
    text_auto='.0f'
)

fig5.update_layout(
    xaxis_title='Department',
    yaxis_title='Average Monthly Salary'
)

st.plotly_chart(fig5, use_container_width=True, config={'displayModeBar': False})

# Job Satisfaction Analysis

satisfaction_data = pd.crosstab(
    df['JobSatisfaction'],
    df['Attrition'],
    normalize='index'
) * 100

satisfaction_data = satisfaction_data.reset_index()


fig6 = px.line(
    satisfaction_data,
    x='JobSatisfaction',
    y='Yes',
    markers=True,
    title='Attrition Rate by Job Satisfaction'
)

fig6.update_traces(
    line=dict(color='#00BFA6', width=3),
    marker=dict(size=10),
    text=satisfaction_data['Yes'].round(1),
    textposition='top center'
)

fig6.update_layout(
    xaxis_title='Job Satisfaction Level',
    yaxis_title='Attrition Rate (%)',
    showlegend=False
)
fig6.update_xaxes(
    tickmode='array',
    tickvals=[1, 2, 3, 4],
    ticktext=['Low', 'Medium', 'High', 'Very High']
)
st.plotly_chart(fig6, use_container_width=True, config={'displayModeBar': False})
