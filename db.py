from astrapy import DataAPIClient
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

ENDPOINT = os.getenv("ASTRA_ENDPOINT")
TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")

if not ENDPOINT:
    raise ValueError("ASTRA_ENDPOINT environment variable not set.")
if not TOKEN:
    raise ValueError("ASTRA_DB_APPLICATION_TOKEN environment variable not set.")


@st.cache_resource
def get_db():
    client = DataAPIClient(TOKEN)
    db = client.get_database_by_api_endpoint(ENDPOINT)
    return db

db = get_db()
collection_names = ["personal_data", "notes"]
existing_collections = db.list_collection_names()

for collection_name in collection_names:
    if collection_name not in existing_collections:
        db.create_collection(collection_name)
    
personal_data_collection = db.get_collection("personal_data")
notes_collection = db.get_collection("notes")
