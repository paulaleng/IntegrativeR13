from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    TextRecord.objects.create(content="Hello from Django!")
    return HttpResponse("Record added successfully!")

def show_records(request):
    records = TextRecord.objects.all()
    output = "<br>".join([record.content for record in records])
    return HttpResponse(output)

def home(request):
    return HttpResponse("Hello, Welcome to my Django App!")