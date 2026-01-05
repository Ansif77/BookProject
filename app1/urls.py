from django.urls import path
from .import views



urlpatterns = [
   
    path('',views.home,name='home' ),
    path('about/', views.about,name='about'),
    path('viewbook/',views.view_book,name='viewbook'),
    path('createbook/',views.create_book,name='createbook'),
    path('updatebook/<int:id>',views.update_book,name='updatebook'),
    path('deletebook/<int:id>',views.delete_book,name='deletebook'),
    path('registeruser/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('addcart/<int:book_id>',views.add_cart,name='add_cart'),
    path('viewcart/',views.view_cart,name='viewcart'),
    path('buynow/<int:book_id>',views.buy_now,name='buynow'),
    path('success/',views.success,name='success'),
    path('camcel/',views.cancel,name='cancel'),
]