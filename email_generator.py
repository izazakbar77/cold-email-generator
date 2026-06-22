import os
from dotenv import load_dotenv
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

def generate_email(job_desc, portfolio_context):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise Exception("GROQ API key not loaded")
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        api_key=api_key
    )
    prompt = PromptTemplate.from_template("""
You are an AI cold email writer.
Job Description:
{job_desc}
Portfolio:
{portfolio}
Write a professional cold email.
""")
    chain = prompt | llm
    return chain.invoke({
        "job_desc": job_desc,
        "portfolio": portfolio_context
    }).content