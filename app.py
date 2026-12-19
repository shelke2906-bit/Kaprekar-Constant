import random
import streamlit as st

st.set_page_config(page_title="Kaprekar's Constant", page_icon="🔢")
st.markdown('''<style>
.stApp {background:#0b1c35;color:#fff;}
h1,h2,h3 {color:#f5d787!important;}
.stMarkdown p, label {color:#f5d787!important;}
.stButton button, .stFormSubmitButton button {background:#d4af37!important;color:black!important;font-weight:bold!important;width:100%;}
.stButton button p,.stFormSubmitButton button p {color:black!important;}
</style>''', unsafe_allow_html=True)
st.markdown("""
<style>
.royal-header {
    text-align: center;
    border: 2px solid #d4af37;
    border-radius: 15px;
    padding: 14px !important;
    background: #08182f;
}
.royal-header .credit-label {
    color: #e9d7a3;
    font-size: 14px;
    margin-top: 8px;
}
.royal-header .credit-name {
    color: #ffffff;
    font-size: clamp(15px, 3.5vw, 19px);
    font-weight: 700;
    line-height: 1.35;
}
.royal-header .event-banner {
    background: transparent;
    color: #f5d787;
    border-radius: 0;
    padding: 0;
    margin-top: 10px;
}
.event-banner .event-title {
    font-size: clamp(20px, 5vw, 29px);
    font-weight: 900;
    color: #f5d787;
    line-height: 1.2;
}
.event-banner .event-date {
    font-size: 15px;
    font-weight: 800;
    margin-top: 4px;
}
.project-heading {
    text-align: center;
    margin: 14px 0 0;
}
.royal-header h1,
.royal-header h2,
.royal-header h3,
.royal-header p {
    margin: 0 !important;
    padding: 3px !important;
    line-height: 1.2 !important;
}

.royal-header hr {
    margin: 5px 0 !important;
}

.royal-header h1 {
    font-size: 24px !important;
}

.royal-header h2 {
    font-size: 22px !important;
}

.royal-header h3 {
    font-size: 16px !important;
}
</style>
<div class="royal-header">
    <h1>K.T.H.M. COLLEGE</h1>
    <h3>DEPARTMENT OF MATHEMATICS</h3>
    <hr style="border-color:#d4af37;">
    <div class="credit-label">Under the Guidance of</div>
    <div class="credit-name">Prof. Dr. Anjali K. Shinde</div>
    <div class="credit-label">Designed by</div>
    <div class="credit-name">Atharv P. Shelke &amp; Nikhil S. Kamble</div>
    <div class="event-banner">
        <div class="event-title">NATIONAL MATHEMATICS DAY</div>
        <div class="event-date">22 DECEMBER 2026</div>
    </div>
</div>
""", unsafe_allow_html=True)
st.title("Kaprekar's Constant")
mode=st.radio('Choose a mode',['4 digits — 6174','3 digits — 495','Challenge — 7 steps'])
k=3 if mode.startswith('3') else 4
target=495 if k==3 else 6174
st.markdown(f'<h1 style="text-align:center;font-size:72px">{target}</h1>',unsafe_allow_html=True)

def steps(n,k,target):
    result=[]
    while n!=target:
        digits=sorted(str(n).zfill(k))
        lo=''.join(digits); hi=''.join(reversed(digits))
        n=int(hi)-int(lo)
        result.append((hi,lo,str(n).zfill(k)))
    return result

def randomize():
    st.session_state[f'number_{k}']=str(random.choice([n for n in range(10**(k-1),10**k) if len(set(str(n)))>1]))

if mode.startswith('Challenge'):
    st.info('Find a four-digit number that takes exactly seven steps to reach 6174!')
st.button('Random Number',on_click=randomize)
with st.form('calculator'):
    raw=st.text_input(f'Enter a {k}-digit number',value='3524' if k==4 else '352',key=f'number_{k}')
    submitted=st.form_submit_button('Discover the Magic')
if submitted:
    if not(raw.isascii() and raw.isdigit() and len(raw)==k and raw[0]!='0' and len(set(raw))>1):
        st.error(f'Enter a {k}-digit number with at least two different digits.')
    else:
        result=steps(int(raw),k,target)
        for i,(hi,lo,n) in enumerate(result,1):
            st.markdown(f'<div style="background:#203854;padding:12px;margin:8px 0;border-radius:8px;color:white;text-align:center">Step {i}<br><b style="font-size:24px">{hi} − {lo} = {n}</b></div>',unsafe_allow_html=True)
        st.success(f'{target} reached in {len(result)} steps!')
        if mode.startswith('Challenge'):
            if len(result)==7: st.balloons(); st.success('Challenge completed!')
            else: st.info('Try another number!')
        else: st.balloons()
with st.expander('The mathematics behind the magic'):
    st.write('Arrange the digits in descending and ascending order, subtract the smaller number from the larger, and repeat. Keep leading zeros in intermediate results.')
    st.write('Every valid four-digit starting number reaches 6174 within seven steps. Every valid three-digit starting number reaches 495 within six steps.')
    st.write('7641 − 1467 = 6174; 954 − 459 = 495. These are fixed points of the process.')
    st.write('This process is named after Indian mathematician D. R. Kaprekar.')
