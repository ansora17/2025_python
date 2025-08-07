import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt

st.title("안녕하세요_안소라")
st.header("여기는 header")

# df = pd.DataFrame({
#     "first" :[1,2,3,4],
#     "second" :[10,20,30,40]

# })

# st.dataframe(df)
# st.table(df)

# st.metric(label="온도", value ="10", delta="1.2")
# st.metric(label="삼성전자", value ="60,000", delta="-1.2")


# fig,ax=plt.subplots()

# ax.plot(df)
# st.pyplot(fig)

# st.line_chart(df)
# st.bar_chart(df)

tex

button = st.button("버튼")

if button:
    st.write(f'안녕하세요. {}')