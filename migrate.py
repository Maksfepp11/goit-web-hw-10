import os
import django
from pymongo import MongoClient

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from quotes.models import Author, Quote

def run_migration():
    # Твоє підключення до MongoDB
    client = MongoClient("ТВОЙ_URI_З_МИНУЛОГО_ДЗ") 
    db = client.hw09

    for a in db.authors.find():
        Author.objects.get_or_create(
            fullname=a['fullname'],
            born_date=a['born_date'],
            born_location=a['born_location'],
            description=a['description']
        )

    for q in db.quotes.find():
        author = Author.objects.get(fullname=q['author'])
        Quote.objects.get_or_create(quote=q['quote'], author=author, tags=",".join(q['tags']))

if __name__ == "__main__":
    run_migration()