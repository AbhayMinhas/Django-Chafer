from django.urls import path
from . import views
# . means the current directory
urlpatterns = [
    path('',views.home,name='blog-home'),
    path('about/',views.about,name='blog-about'),
]
#name as blog-home instead of home 
##this is for a reverse lookup on this route and naming this as generic as home could collide with app routes 
##i.e if we have a store app then maybe they have an app that has a home route also



