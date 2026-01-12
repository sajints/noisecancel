from transformers import TextIteratorStreamer, AutoTokenizer, AutoModelForCausalLM, pipeline, BitsAndBytesConfig
import streamlit as st
from streamlit_chat import message
import torch
from langchain.llms import HuggingFacePipeline

@st.cache_resource
def load_llm():
    model_name = "HuggingFaceH4/zephyr-7b-beta"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    
    quantization_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
    )

    model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config,
    device_map="auto",
    # Force the CPU to stay under a specific limit (e.g., 4GB)
    max_memory={0: "1GiB", "cpu": "2GiB"}, 
    # Use disk space when RAM/VRAM is full
    offload_folder="offload",
    low_cpu_mem_usage=True
)

    pipe = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=512,
        # Remove device_map="auto" here as the model is already on device
    )
    return HuggingFacePipeline(pipeline=pipe)

# chat = load_llm()