import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.environ["SUPABASE_URL"]
key = os.environ["SUPABASE_PUBLISHABLE_KEY"]

supabase = create_client(url, key)

def get_barang():
    respons = (
        supabase.table("items")
        .select("nama_barang")
        .execute()
    )
    return respons.data