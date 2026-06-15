from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', views.signup, name='signup'),
    path('post/', views.post_job, name='post_job'),
    path('applicants/<int:pk>/', views.view_applicants, name='view_applicants'),
    path('edit/<int:pk>/', views.edit_internship, name='edit_job'),
    path('delete/<int:pk>/', views.delete_internship, name='delete_job'),
    path('apply/<int:pk>/', views.apply_now, name='apply_now'),
    path('application-success/', views.application_success, name='application_success'),
]