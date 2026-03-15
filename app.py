import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Result Dashboard", layout="wide")

st.title("📊 Dynamic Semester 3 Dashboard")
st.markdown("Type your marks directly into the table below to update the charts!")

# 1. INITIAL DATA: We start with your subjects but empty/zero marks
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame({
        'Subject': ['Maths for Comp. Eng.', 'Discrete Structures', 'Analysis of Algorithm', 'Comp. Org & Arch', 'Cyber Security'],
        'IA': [0, 0, 0, 0, 0],
        'ESE': [0, 0, 0, 0, 0],
        'Total': [0, 0, 0, 0, 0]
    })

# 2. THE EDITABLE TABLE: This is where you put your marks
st.subheader("📝 Marks Entry (Edit Cells Below)")
edited_df = st.data_editor(
    st.session_state.df, 
    num_rows="dynamic", 
    use_container_width=True,
    key="marks_editor"
)

# Logic to auto-calculate Total if they change IA or ESE
edited_df['Total'] = edited_df['IA'] + edited_df['ESE']

# 3. THE VISUALS: They react instantly to the table above
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    st.subheader("IA vs ESE Analysis")
    # Preparing data for the grouped bar chart
    plot_df = edited_df.melt(id_vars='Subject', value_vars=['IA', 'ESE'], var_name='Type', value_name='Marks')
    fig_bar = px.bar(plot_df, x='Subject', y='Marks', color='Type', barmode='group', text_auto=True)
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    st.subheader("Total Marks Weightage")
    fig_pie = px.pie(edited_df, values='Total', names='Subject', hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

# 4. EXPORT: In case they want to save their work
st.download_button(
    label="📥 Download as CSV",
    data=edited_df.to_csv(index=False),
    file_name="my_semester_marks.csv",
    mime="text/csv"
)