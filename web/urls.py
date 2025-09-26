from django.urls import path,include
from .views import index_page,blog_page,blog_details,portfolio_page
urlpatterns = [
  path("",index_page,name="dashboard"),
  path("blog/",blog_page,name="blog"),
  path("blog-details/",blog_details,name="blog-details"),
  path("portfolio/",portfolio_page,name="portfolio"),

]