from django.shortcuts import render, redirect, get_object_or_404
from .models import Article


def articles(request):
    posts = Article.objects.all()
    return render(request, "articles/articles.html", {"posts": posts})


def create_article(request):
    if request.method == "POST":
        title = request.POST.get("title")
        text = request.POST.get("text")

        Article.objects.create(title=title, text=text)
        return redirect("/articles")

    return render(request, "articles/create.html")


def edit_article(request, id):
    post = get_object_or_404(Article, id=id)

    if request.method == "POST":
        post.title = request.POST.get("title")
        post.text = request.POST.get("text")
        post.save()
        return redirect("/articles")

    return render(request, "articles/edit.html", {"post": post})
