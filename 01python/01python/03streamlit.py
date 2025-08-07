import streamlit as st
import pandas as pd
import numpy as np

# st.text("hello streamlit")

# st.title("나의 첫 streamlit")
# st.write("이것은 dataframe 예제입니다.")

df = pd.DataFrame(
    np.random.randn(10,2),
    columns=['x','y']
)


# st.write(np.random.randn(10,2))
# st.dataframe(df)
# st.line_chart(df)

st.title("이것이 타이틀입니다.")
st.header("여기는 header")
st.subheader("여기는 subheader 입니다.")
st.caption("여기는 caption")

sample_code = '''
def funtion():
    print("test")
'''

st.code(sample_code,language='python')
st.text("안녕하세요 txst 입니다.")

st.markdown("## 안녕하세요")

sample_table='''
|이름|나이|직업|
|---|---|---|
|안소라|31|개발자|
'''
st.markdown(sample_table)