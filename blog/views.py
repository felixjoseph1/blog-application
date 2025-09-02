from django.shortcuts import render
from django.http import HttpResponse

from blog.models import Post

# Create your views here.
def home(request):

    posts = [
        {
            "author": "Felix",
            "title": "My First Blog Post",
            "content": "This is my very first post in Django. Excited to start building cool projects!",
            "date_posted": "2025-09-02"
        },
        {
            "author": "Felix",
            "title": "Django is Awesome",
            "content": "I’m learning how to build a blog with Django. Templates and models make it super easy!",
            "date_posted": "2025-09-01"
        }
    ]

    context={
        'posts':Post.objects.all()
    }

    return render(request,"blog/home.html",context)

def about(request):
    return render(request,"blog/about.html",{"title":"About"})


