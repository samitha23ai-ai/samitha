import streamlit as st
score=0
st.header("1.samitha's favourite Food")
food1=st.selectbox("Choose the correct Answer:",["Biriyani","Noodles","Chicken Rice","Prawn"]
                  ,index=None)
if food1 is not None:
    if food1=="Chicken Rice":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        


st.header("2.samitha's favourite flavour in icecream")
food2=st.selectbox("Choose the correct Answer:",["Vennila","Chocolate","ButterScotch","BlackCurrent"]
                  ,index=None)
if food2 is not None:
    if food2=="Chocolate":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("3.samitha's hobbie in free time")
food3=st.selectbox("Choose the correct Answer:",["Dance","Sing","Drawing","Listening to Music"]
                  ,index=None)
if food3 is not None:
    if food3=="Listening to Music":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
st.header("4.samtha's favourite cartoon")
food4=st.selectbox("Choose the correct Answer:",["Shinchan","Doraemon","Ninja Hattori","Dora"]
                  ,index=None)
if food4 is not None:
    if food4=="Shinchan":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("5.samitha's favourite fruit")
food5=st.selectbox("Choose the correct Answer:",["Apple","PassionFruit","Avagardo","Chikku"]
                  ,index=None)
if food5 is not None:
    if food5=="Avagardo":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("6.samitha's favourite Fast Food")
food6=st.selectbox("Choose the correct Answer:",["Tandoori","Chicken Pakoda","Grill","Noodles"]
                  ,index=None)
if food6 is not None:
    if food6=="Tandoori":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("7.samitha's favourite sweet")
food7=st.selectbox("Choose the correct Answer:",["Paalkova","Orange laddu","Bread Alwa","Gulab Jamun"]
                  ,index=None)
if food7 is not None:
    if food7=="Orange laddu":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("8.samitha's favorite actor")
food8=st.selectbox("Choose the correct Answer:",["Vijay","Ajith","Dulquer Salman","Dhanush"]
                  ,index=None)
if food8 is not None:
    if food8=="Dhanush":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
        
st.header("9.what type of Genre that sami watch")
food9=st.selectbox("Choose the correct Answer:",["Horror","Comedy","Thriller","Fiction"]
                  ,index=None)
if food9 is not None:
    if food9=="Horror":
        st.success("correct")
        score=score+1
    else:
        st.error("wrong")
        
st.header("your Score")
st.write(f"Your Score:**{score}/9**")
