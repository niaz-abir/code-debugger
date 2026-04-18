import streamlit as st
from api_calling import debug_code_generator
from PIL import Image

st.title("AI code Debugger ")
st.markdown("upload your error screenshots and get instant debugging help")
st.divider()

# Custom CSS to change background color
st.markdown(
    """
    <style>
    .stApp {
        background-color: #001A23; /* Change this hex code to your preferred color */
    }
    
    /* Optional: Change the Sidebar background color */
    [data-testid="stSidebar"] {
        background-color: #00151c;
    }
    </style>
    """,
    unsafe_allow_html=True
)

with st.sidebar:
    st.header("controls:")

    #multiple image upload option
    images= st.file_uploader("upload your error screenshots",type=["jpg","jpeg","png"],accept_multiple_files=True)
    
    pil_images=[]

    for img in images:
       pil_img= Image.open(img)
       pil_images.append(pil_img)


    if images:
        if len(images)>3:
             st.error("Upload three image")

        else:
          col= st.columns(len(images))
          st.subheader("uploaded image")
          for i,img in enumerate(images):
              with col[i]:
                  st.image(img)


    mode= st.selectbox("choose output type",("Solution with code"),index=None)

    pressed= st.button("Debug Code", type="primary")



if pressed:
       if not images:
         st.error("please upload at least one image")
       if not mode:
        st.error("please select your option")

       if images and mode:
          with st.container(border=True):
             st.subheader("Your answer is here")

          with st.spinner("Note is writing for you"):
             generate_bugg= debug_code_generator(pil_images,mode)
             st.markdown(generate_bugg)

        

            



