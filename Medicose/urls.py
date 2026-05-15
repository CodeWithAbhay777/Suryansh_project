from django.urls import path
from Medicose import views
# from Medicose.views import Detail_view
# from Medicose.views import records_view
# from Medicose.views import doctor_view
# from Medicose.views import about_view
# from Medicose.views import login_view


urlpatterns = [
    path('',views.index,name="home"),
    path('about/',views.about_view,name="about"),
    path('Detail/',views.Detail_view,name="Detail"),
    path('services/',views.services,name="services"),
    path('contact/',views.contact,name="contact"),
    path('records/',views.records_view,name="records"),
    path('login/',views.login_view,name="login"),
    path('register/',views.register_view,name="register"),
    path('logout/', views.logout_view, name='logout'),
    path('doctor/',views.doctor_view,name="doctor"),
    path('add-doctor/', views.add_doctor, name='add_doctor'),
    path('chat/',views.chat_view, name='chat'),
    path('profile/',views.profile_view, name='profile'),
    path('guidence/',views.guidence_view, name='guidence'),
   

]

