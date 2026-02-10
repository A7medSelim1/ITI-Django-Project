from django.shortcuts import render, get_object_or_404
from .models import Post
from .models import eradet
from .models import eraisl
# Create your views here.
def blog(request):
    posts = Post.objects.all()

    return render(request, 'blog/Homepage.html',{'posts': posts})

def About(request):
    posts = Post.objects.all()
    return render(request, 'blog/Aboutpage.html',{'posts': posts})

def anera_detail(request, post_id):
    post = get_object_or_404(eradet, pk=post_id)
    return render(request, 'blog/anera_detail.html',{'post': post})

def isera_detail(request, post_id):
    post = get_object_or_404(eraisl, pk=post_id)
    return render(request, 'blog/isera_detail.html',{'post': post})


def Contact(request):
    posts = Post.objects.all()
    return render(request, 'blog/Contact.html',{'posts': posts})

def Ancient(request):
    posts = eradet.objects.all()
    return render(request, 'blog/Ancientera.html',{'posts': posts})

def Islamic(request):
    posts = eraisl.objects.all()
    return render(request, 'blog/Islamicera.html',{'posts': posts})
