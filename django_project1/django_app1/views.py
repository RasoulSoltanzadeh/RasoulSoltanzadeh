#views.py file:
from email import message
from django.views import View
from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from inquirer import password
from .models import Car, MemberCarRelationship
from .forms import LoginForm, RegisterForm, ProfileForm, CarModelForm, ChangePasswordForm, RoleModelForm

TRY_ERRER = 'Invalid Try.'
FORM_ERRER = 'Invalid form.'
AUTH_ERRER = 'User authentication problem.'

# Create your views here.
class RegisterView(View):
    def post(self, request : HttpRequest) -> HttpResponse:
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(username=form.cleaned_data.get('username'), email=form.cleaned_data.get('email'), password=form.cleaned_data.get('password'))
            login(request=request, user=user)
            messages.success(request=request, message='You got registered successfully.', extra_tags='home_message')
            return redirect('home')
        else:
            context = {'form' : form, 'error' : FORM_ERRER}
            return render(request=request, template_name='django_app1/register.html', context=context)

    def get(self, request : HttpRequest) -> HttpResponse:
        request.session['from'] = 'register'
        form = RegisterForm()
        context = {'form' : form}
        return render(request=request, template_name='django_app1/register.html', context=context)

############################################################################################################################################
class LoginView(View):
    def post(self, request : HttpRequest) -> HttpResponse:
        form = LoginForm(request.POST)
        if form.is_valid(request):
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            auth = authenticate(request=request, username=username, password=password)
            if auth is not None:
                login(request=request, user=auth)
                next_url = None
                next_url = request.POST.get('next') or request.GET.get('next')
                messages.success(request=request, message='You got logged-in successfully.', extra_tags=(next_url or 'home') + '_message')   
                if next_url and url_has_allowed_host_and_scheme(next_url, {request.get_host()}): return redirect(next_url)
                else: return redirect('home')
            else:
                context = {'error': AUTH_ERRER, 'next' : 'home'}
                return render(request=request, template_name='django_app1/error.html', context=context)
        else: 
            context = {'form' : form, 'message' : request.session['m1'] or FORM_ERRER}
            return render(request=request, template_name='django_app1/login.html', context=context)

    def get(self, request : HttpRequest) -> HttpResponse:
        request.session['from'] = 'login'
        form = LoginForm()
        next_url = request.GET.get('next') or 'home'
        message = 'You are not logged in.' if request.GET.get('next') else ''
        context = {'form' : form, 'next' : next_url, 'message' : message}
        return render(request=request, template_name='django_app1/login.html', context=context)

############################################################################################################################################
class ProfileView(LoginRequiredMixin, View):
    login_url = 'login'
    def post(self, request : HttpRequest) -> HttpResponse:
        form = ProfileForm(request.user, request.POST)
        self.temp_form = form
        if form.is_valid(): 
            request.user.username = form.cleaned_data.get('username')
            request.user.email = form.cleaned_data.get('email')
            request.user.save()
            messages.success(request=request, message='Profile updated successfully.', extra_tags='home_message')
            return redirect('home')
        else: 
            context = {'form' : form, 'error' : FORM_ERRER}
            return render(request=request, template_name='django_app1/profile.html', context=context)
    
    def get(self, request : HttpRequest) -> HttpResponse:
        request.session['from'] = 'profile'
        form = ProfileForm()
        context = {'form' : form}
        return render(request=request, template_name='django_app1/profile.html', context=context)

############################################################################################################################################
class ChangePasswordView(LoginRequiredMixin, View):
    login_url = 'login'
    def post(self, request : HttpRequest) -> HttpResponse: 
        form = ChangePasswordForm(request.POST)
        if form.is_valid(): 
            request.user.set_password(form.cleaned_data.get('password'))
            request.user.save()
            update_session_auth_hash(request=request, user=request.user)
            login(request=request, user=request.user)
            messages.success(request=request, message='Password changed successfully.', extra_tags='profile_message')
            return redirect('profile')
        else:
            context = {'form' : form, 'error' : FORM_ERRER}
            return render(request=request, template_name='django_app1/change_password.html', context=context)

    def get(self, request : HttpRequest) -> HttpResponse: 
        form_name = request.session.get('from')
        if not(form_name == 'profile' or form_name == 'change_password'):
            error_context = {'error': TRY_ERRER, 'next' : 'home'}
            return render(request=request, template_name='django_app1/error.html', context=error_context)        
        form = ChangePasswordForm()
        context = {'form' : form}
        request.session['from'] = 'change_password'
        return render(request=request, template_name='django_app1/change_password.html', context=context)
        

############################################################################################################################################
class AppView(LoginRequiredMixin, View): 
    def post(self, request : HttpRequest) -> HttpResponse: 
        car_form = CarModelForm(request.POST)
        role_form = RoleModelForm()
        if car_form.is_valid(): 
            car_form.save()
            message = 'record saved successfully.'
            context = {'car_form' : car_form, 'role_form' : role_form , 'message' : message}
        else: context = {'car_form' : car_form, 'role_form' : role_form, 'error' : FORM_ERRER}
        return render(request=request, template_name='django_app1/app.html', context=context)
    
    def get(self, request : HttpRequest) -> HttpResponse:
        request.session['from'] = 'app'
        error = FORM_ERRER if request.session['err_flag'] else ''
        request.session['err_flag'] = False
        car_form = CarModelForm()
        role_form = RoleModelForm()
        context = {'car_form' : car_form, 'role_form' : role_form, 'error' : error}
        return render(request=request, template_name='django_app1/app.html', context=context)

############################################################################################################################################
class RoleView(View):
    def post(self, request : HttpRequest) -> HttpResponse: 
        role_form = RoleModelForm(request.POST)
        if role_form.is_valid():
            role_form.save()
            request.session['from'] = 'role'
            messages.success(request=request, message='role saved successfully.', extra_tags='role_message')
        else: request.session['err_flag'] = True
        return redirect('app')
    
############################################################################################################################################
def logout_view(request : HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated: 
        context = {'error' : AUTH_ERRER, 'next' : 'home'}
        return render(request=request, template_name='django_app1/error.html', context=context)
    if request.method == 'POST':
        logout(request=request)
        messages.success(request=request, message='You got logged-out successfully.', extra_tags='home_message')
        return redirect('home')
    context = {'error' : TRY_ERRER, 'next' : 'home'}
    return render(request=request, template_name='django_app1/error.html', context=context)

############################################################################################################################################
def home_view(request : HttpRequest) -> HttpResponse: 
    request.session['from'] = 'home'
    request.session['err_flag'] = False
    return render(request=request, template_name='django_app1/home.html')


