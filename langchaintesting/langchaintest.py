import os 
from langchain.document_loaders import TextLoader
from langchain.document_loaders import PyPDFLoader
from langchain.indexes import VectorstoreIndexCreator
from langchain_text_splitters import TokenTextSplitter
from langchain_chroma.vectorstores import Chroma
from langchain_core.output_parsers.string import StrOutputParser
from langchain_core.messages import SystemMessage
from langchain_core.prompts import (PromptTemplate, HumanMessagePromptTemplate, ChatPromptTemplate)
from langchain_core.runnables import RunnablePassthrough
# from langchain_openai import 
import streamlit as st
from streamlit_chat import message
from sentence_transformers import SentenceTransformer #sentence_transformers==5.1.0

from langchain.chains import RetrievalQA
from langchain.llms import HuggingFacePipeline
from transformers import TextIteratorStreamer, AutoTokenizer, AutoModelForCausalLM, pipeline, BitsAndBytesConfig
from threading import Thread
from langchain.prompts import ChatPromptTemplate
from langchain_community.embeddings import HuggingFaceEmbeddings
from queue import Empty

import torch
from vectorstore import load_vectorstore
from hfmodel import load_llm

############################start load_vectorstore()
# loader_pdf= PyPDFLoader(r"C:\Users\sajin\Downloads\Intro+to+AI+-+Course+notes.pdf")
# docs_list = loader_pdf.load()

# token_splitter = TokenTextSplitter(encoding_name="cl100k_base", chunk_size=200,chunk_overlap=40)

# docs_tokens = token_splitter.split_documents(docs_list)
# # Initialize the embedding model
# embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
# #embedding = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2') # 
# #SentenceTransformer(r"C:\Users\STSadanandan\models\all-MiniLM-L6-v2\git")

# vectorstore = Chroma.from_documents(documents=docs_list, embedding=embedding,persist_directory="./intro-to-ai")

# retriever = vectorstore.as_retriever(search_type='mmr',search_kwargs={'k':1, 'lambda_mult':0.7})
#########################end
vectorstore = load_vectorstore()
retriever = vectorstore.as_retriever(search_type='mmr', search_kwargs={'k':1, 'lambda_mult':0.7})

# print(retriever.invoke("What did Alan Turing do?")[0].page_content)

# chat=ChatOpenAI(model_name="gpt-4o", temperature=0)
# str_output_parser = StrOutputParser
# chain = ({'context': retriever, 'question': RunnablePassthrough()} | chat_prompt_template_retrieving | chat | str_output_parser)
# Initialize free LLM (e.g., Zephyr-7B)
#below lines are alternative for above commented codes
##################################################start
# model_name = "HuggingFaceH4/zephyr-7b-beta"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# # model = AutoModelForCausalLM.from_pretrained(model_name)
# quantization_config = BitsAndBytesConfig(
#     load_in_4bit=True,
#     bnb_4bit_compute_dtype=torch.float16, # Use float16 for GPU speed
#     bnb_4bit_quant_type="nf4",
#     bnb_4bit_use_double_quant=True,
# )

# # 2. Load model with GPU settings
# model = AutoModelForCausalLM.from_pretrained(
#     model_name,
#     quantization_config=quantization_config,
#     device_map="auto",            # Automatically finds your GPU
#     low_cpu_mem_usage=True,       # Prevents loading the whole model into RAM first
#     torch_dtype=torch.float16,    # Ensures weights stay small
# )

# # Create pipeline with longer timeout
# pipe = pipeline(
#     "text-generation",
#     model=model,
#     tokenizer=tokenizer,
#     max_new_tokens=512,
#     streamer=TextIteratorStreamer(tokenizer, timeout=20),  # Increase timeout
#     device_map="auto"
# )

# # Replace ChatOpenAI with HuggingFacePipeline
# chat = HuggingFacePipeline(pipeline=pipe)
########################################################end
chat = load_llm()
# Keep your existing prompt template and retrieval setup
chat_prompt_template_retrieving = ChatPromptTemplate.from_template(
    "Answer using this context: {context}\nQuestion: {question}"
)

# Your existing chain
chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | chat_prompt_template_retrieving
    | chat
    | StrOutputParser()
)

# response = chain.stream('What did Alan Turing do?')
# for chunk in response:
#     print(chunk, end ="")

st.header ("Q&A chatbot", divider = True)
question = st.text_input("\nType your question\n")

