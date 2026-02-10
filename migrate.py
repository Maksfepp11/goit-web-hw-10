import os
import django
from pymongo import MongoClient
from dotenv import load_dotenv
import certifi

load_dotenv()

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from quotes.models import Author, Quote

def run_migration():
    uri = os.getenv("MONGO_URI")
    client = MongoClient(uri, tlsCAFile=certifi.where()) 

    
    db = client.hw08 

    print("Починаємо міграцію авторів...")
    for a in db.authors.find():
        Author.objects.get_or_create(
            fullname=a['fullname'],
            born_date=a['born_date'],
            born_location=a['born_location'],
            description=a['description']
        )

    print("Починаємо міграцію цитат...")
    for q in db.quotes.find():
        author = Author.objects.filter(fullname=q['author']).first()
        if author:
            Quote.objects.get_or_create(
                quote=q['quote'], 
                author=author, 
                tags=",".join(q['tags']) if isinstance(q['tags'], list) else q['tags']
            )
            
    print("Міграція завершена!")

if __name__ == "__main__":
    run_migration()