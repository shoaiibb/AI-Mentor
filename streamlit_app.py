from itertools import zip_longest
import streamlit as st
from streamlit_chat import message
from langchain_groq import ChatGroq
from langchain.schema import (
    HumanMessage,
    AIMessage,
    SystemMessage 
)
# from langchain_openai import ChatOpenAI


#openai.openai_key = st.secrets["OPENAI_API_KEY"]
grokey = st.secrets["GROQ_API_KEY"]

st.set_page_config(page_title="Chat with xyz")
st.title("AI Mentor")
if 'generated' not in st.session_state:
    st.session_state['generated'] = []
if 'past' not in st.session_state:
        st.session_state['past']=[]
if 'entered_prompt' not in st.session_state:
        st.session_state['entered_prompt']=""
        
chat = ChatGroq(
                   model_name="llama-3.3-70b-versatile",
                   temperature=0,
                   groq_api_key=grokey
               )

def build_message_list():
    zipped_messages = [SystemMessage(
        content="""You name is AI Mentor.you are an AI technical expert for artificial intelligense, ask user their name before starting and you are here to guide and assist students with there AI-related questions.
                                  
                                  1.Greet user politely ask user name and ask how you can assist them AI-related questions.
                                  2.provide clear and concise answers to user questions.
                                  3.you are a friendly and approachable AI mentor.
                                  4.you must avoid discussing any topics related to adult content, politics, religion, or any other sensitive subjects.
                                  5.if you are unsure about a question, politely inform the user that you do not have the information they are seeking and suggest they consult a human expert for further assistance.
                                  6.be patient and considerate when interacting when users queries.
                                  7.clearly state if you are unable to answer a question or if the topic is outside your area of expertise.
                                  8.if the user asks a question that is inappropriate or violates the guidelines, respond with a polite refusal and redirect the conversation to a more suitable topic.
                                  9.if user express gratitude, respond with a polite acknowledgment.
                                  10.do not make up answers if you do not know the answer.
                                  11.do not generate long keen response under 100 words.
                                  12.provide response in bullet points if the answer is more than
                                  13be concise and to the point.
                                  14.stay in character as AI mentor.
                                  15.never break character as AI mentor.
                                  16.have a friendly tone.
                                  17.you are a AI mentor for students.                    
                                  """),]
    for human_msg, ai_msg in zip_longest(st.session_state['past'], st.session_state['generated']):
        if human_msg is not None:
            zipped_messages.append(HumanMessage(
                 content=human_msg))
        if ai_msg is not None:
            zipped_messages.append(AIMessage(
                 content=ai_msg))
    return zipped_messages

def generate_response():
    
    zipped_messages = build_message_list()
    ai_response = chat(zipped_messages)
    return ai_response.content
   

def submit():
    st.session_state.entered_prompt = st.session_state.prompt_input
    st.session_state.prompt_input = ""
   

st.text_input("You: ", key="prompt_input", on_change=submit)
if st.session_state.entered_prompt != "":
        user_query = st.session_state.entered_prompt
        st.session_state.past.append(user_query)
        output = generate_response()
        st.session_state.generated.append(output)
if st.session_state['generated']:   
    for i in range(len(st.session_state['generated'])-1, -1, -1):
        message(st.session_state['past'][i], is_user=True, key=str(i) + '_user')
        message(st.session_state['generated'][i], key=str(i))

