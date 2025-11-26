import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title='BMI Calculator',layout='centered')

st.title('🧍 BMI Calculator')
st.write('Lets Calculate Your **Body Mass Index (BMI)** And Understand What It Means')

st.header('Enter Your Details')
height = st.number_input('Enter Your Height in cm',min_value=50.0,max_value=250.0,value=170.0,step=0.1)
weight = st.number_input('Enter Your Weight in kg',min_value=10.0,max_value=300.0,value=70.0,step=0.1)

st.write(f'Your Height is : {height:.2f} cm')
st.write('Your Weight is :',weight,'kg')

if st.button('Calculate BMI'):
    h_m = height/100  # convert cm to meter
    bmi = weight/(h_m**2)
    st.success(f'Your BMI is : **{bmi:.2f}**')

    if bmi < 18.5:
        category = 'Underweight'
        color = "#00A4F0"
    elif 18.5 <= bmi < 25:
        category = 'Normal weight'
        color = "#0ACF83"
    elif 25 <= bmi < 30:
        category = 'Overweight'
        color = "#FFA500"
    else:
        category = 'Obesity'
        color = "#FF4C4C"
    st.markdown(f'<h3 style="color:{color};">You are categorized as: {category}</h3>', unsafe_allow_html=True)
st.header('BMI Range Chart')
bmi_data = pd.DataFrame({'Category': ['Underweight', 'Normal weight', 'Overweight', 'Obesity'],'Range': [18.5,25,30,40]})




 # Define custom colors for each category
color_scale = alt.Scale(
     domain=['Underweight', 'Normal weight', 'Overweight', 'Obesity'],
     range=['#00A4F0', '#0ACF83', '#FFA500', '#FF4C4C']
 )

#create chart
chart = (alt.Chart(bmi_data).mark_bar().encode(
        x=alt.X('Category', sort=['Underweight', 'Normal weight', 'Overweight', 'Obesity']),
        y='Range',
        color=alt.Color('Category', scale=color_scale)
    ).properties(
        title='BMI Category Distribution'
    )
    .properties(width=600, height=400)
)

st.altair_chart(chart,width='stretch')

