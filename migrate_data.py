import os
import django
from pymongo import MongoClient


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from quotes.models import Author, Quote

def migrate():

    
    uri = "mongodb+srv://maksumfilyas808_db_user:Maks24092007@cluster0.hlv6ew9.mongodb.net/hw08?retryWrites=true&w=majority&appName=Cluster0"
    client = MongoClient(uri)
    db = client.hw08 

    print(f"Підключення до бази: {db.name}")
    print(f"Знайдено авторів у MongoDB: {db.authors.count_documents({})}")
    print(f"Знайдено цитат у MongoDB: {db.quotes.count_documents({})}")
    print("Починаємо міграцію авторів...")
    authors = db.authors.find()
    for a in authors:
    
        Author.objects.get_or_create(
            fullname=a['fullname'],
            born_date=a['born_date'],
            born_location=a['born_location'],
            description=a['description']
        )

    print("Починаємо міграцію цитат...")
    quotes = db.quotes.find()
    for q in quotes:
        author_name = q.get('author')
      
        author = Author.objects.filter(fullname=author_name).first()
        
        if author:
            tags_list = q.get('tags', [])
            Quote.objects.get_or_create(
                quote=q['quote'],
                author=author,
                tags=",".join(tags_list) if isinstance(tags_list, list) else tags_list
            )
    print("Міграція успішно завершена!")

if __name__ == '__main__':
    migrate()