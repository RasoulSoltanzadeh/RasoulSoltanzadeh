from django.urls import path
from . import views

urlpatterns = [
    path(route='', view=views.home_view, name='home'),
    path(route='logout/', view=views.logout_view, name='logout'),
    path(route='register/', view=views.RegisterView.as_view(), name='register'),
    path(route='login/', view=views.LoginView.as_view(), name='login'),
    path(route='profile/', view=views.ProfileView.as_view(), name='profile'),
    path(route='profile/change_password/', view=views.ChangePasswordView.as_view(), name='change_password'),
    path(route='app/', view=views.AppView.as_view(), name='app'),
    path(route='app/role', view=views.RoleView.as_view(), name='role'),
    # path(route='app/', view=views.app_result, name='app_result'),
    # path(route='app/', view=views.error_view, name='error_view'),
]