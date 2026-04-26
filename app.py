import streamlit as st
from api_calling import note_generator,audio_transcriptor,quiz_generator
from PIL import Image


st.header('Note Summarizer And Quiz Generator')
st.markdown('Upload Images to Summarize note and Generate Quizzes')
st.divider()

with st.sidebar:
    images = st.file_uploader('Upload images',
                                      type=['png','jpg','jpeg'],
                                      accept_multiple_files=True)
    
    if images:
        if len(images)>3:
            st.error('You can upload maximum of 3 images')
        else:
            st.markdown('Upload Successful')
            cols = st.columns(len(images))
            for i,img in enumerate(images):
                with cols[i]:
                    st.image(img)
    
    ## difficulty design
    selected_box = st.selectbox('Please Choose your difficulty:',
                                ['Easy','Medium','Hard'],
                                index=None)
    pressed = st.button('Please click here to initiate',type='primary')

pil_images = []
for img in images:
    pil_img = Image.open(img)
    pil_images.append(pil_img)


if pressed:
    if not images:
        st.error('You must upload 1 images')
    if not selected_box:
        st.error('You must select a difficulty level')
    if images and selected_box:
        # Note generation
        st.container(border=True)
        st.subheader('Your Note')
        # below the code of api calling
        with st.spinner('AI is Generating Notes for you'):
            generated_notes = note_generator(pil_images)
            st.markdown(generated_notes)
        

        # audio transcription
        st.container(border=True)

        with st.spinner('AI is transcribing audio for you'):
            #clearing the puntuachation
            generated_notes = generated_notes.replace('#','')
            generated_notes = generated_notes.replace('*','')
            generated_notes = generated_notes.replace('.','')
            
            generated_audio = audio_transcriptor(generated_notes)
            st.audio(generated_audio)

        # Quiz Generation
        st.container(border=True)
        st.subheader(f'quiz{selected_box} difficulty')
        with st.spinner('AI is generating quiz for you'):
            quizzes = quiz_generator(pil_images,selected_box)
            st.markdown(quizzes)
            




        

        
    
    