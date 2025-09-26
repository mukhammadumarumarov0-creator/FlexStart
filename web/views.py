from django.shortcuts import render

def index_page(request):
    return render(request,"web/index.html")

def blog_page(request):
    return render(request,"web/blog.html")

def blog_details(request):
    return render(request,"web/blog-details.html")

def portfolio_page(request):
    return render(request,"web/portfolio-details.html")
