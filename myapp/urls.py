from django.urls import path
from myapp import views

# add service,product,contact
urlpatterns = [
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('contact/',views.contact,name='my_contact'),
    path('product/',views.product,name='my_product'),
    path('service/',views.service,name='my_service')



]