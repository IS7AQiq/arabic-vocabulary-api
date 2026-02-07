# database.py - HARDCODED VERSION
from supabase import create_client

# ⭐⭐ HARDCODED KEYS ⭐⭐
SUPABASE_URL = "https://ptltzgidpkucvkqrnvhk.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InB0bHR6Z2lkcGt1Y3ZrcXJudmhrIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3MDQwNDY1NiwiZXhwIjoyMDg1OTgwNjU2fQ.kxF8cBrbNHrfRsTvjeOuJtVnOvoyEb6l5vm-xs5ILo0"

class SupabaseDB:
    def __init__(self):
        print("🚀 Connecting to Supabase with hardcoded keys...")
        self.client = create_client(SUPABASE_URL, SUPABASE_KEY)
        print("✅ Connected to Supabase!")
    
    def get_categories(self):
        try:
            response = self.client.table("categories").select("*").execute()
            print(f"📊 Found {len(response.data)} categories")
            return response.data
        except Exception as e:
            print(f"❌ Error: {e}")
            return []
    
    def get_words_by_category(self, category_id: int):
        try:
            response = self.client.table("words").select("*").eq("category_id", category_id).execute()
            print(f"📊 Found {len(response.data)} words in category {category_id}")
            return response.data
        except Exception as e:
            print(f"❌ Error: {e}")
            return []

db = SupabaseDB()