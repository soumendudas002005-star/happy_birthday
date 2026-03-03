import streamlit as st
col1, col2 ,col3 = st.columns(3)
with col2:
    a = st.button("Click me 👆")
if a == True:
   col4,col5,col6 = st.columns(3)
   with col5:
       st.balloons()
       st.image("D:\download\sona ma.jpg",width = 250)
   st.header("Happy Birthday, sona maa 🎂🎈May your day be full of chocolates, gifts, and lots of fun! Keep smiling and shining like a star 🌟Love you always 💖")