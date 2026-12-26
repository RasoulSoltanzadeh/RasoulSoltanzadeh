#forms.py file:
from django import forms
from django.contrib.auth.models import User
from django.http import HttpRequest
from .models import Car, MemberCarRelationship

############################################################################################################################################
class ProfileForm(forms.Form):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    
    def __init__(self, user : User | None = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exclude(pk=self.user.pk).exists(): raise forms.ValidationError('Username is already taken.')
        return username

############################################################################################################################################
class ChangePasswordForm(forms.Form):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)
    
    def clean(self) -> dict:    
        result = super().clean()  
        password = self.cleaned_data.get('password')
        password_confirm = self.cleaned_data.get('password_confirm')
        if password and password_confirm and password == password_confirm: return result
        raise forms.ValidationError('Password is not valid.')

############################################################################################################################################
class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    def is_valid(self, request : HttpRequest, *args, **kwargs) -> bool:
        request.session['m1'] = ''
        if request.user.is_authenticated:
            request.session['m1'] = "User is already authenticated."
            return False
        return super().is_valid()


############################################################################################################################################
class RegisterForm(forms.ModelForm):
    password_confirm = forms.CharField(widget=forms.PasswordInput)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password'] 
        ALL_VAL = '__all__'       

    def clean(self) -> dict:
        clean_data = super().clean()
        password = clean_data.get('password')
        password_confirm = clean_data.get('password_confirm')
        if password and password_confirm and (password != password_confirm):  raise forms.ValidationError('Password is not valid.')
        return clean_data
    
############################################################################################################################################
class CarModelForm(forms.ModelForm):
    def __init__(self, choices : dict[str, str] = {}, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['members'].choices = choices
    
    fuel = forms.ChoiceField(choices={'Petrol':'Petrol', 'Diesel':'Diesel', 'CNG':'CNG', 'LPG':'LPG'})
    seller_type = forms.ChoiceField(choices={'Individual':'Individual', 'Dealer':'Dealer', 'Trustmark Dealer':'Trustmark Dealer'}, widget=forms.Select)
    owner = forms.ChoiceField(choices={'First Owner' : 'First Owner', 'Second Owner' : 'Second Owner', 'Third Owner' : 'Third Owner', 'Fourth & Above Owner' : 'Fourth & Above Owner', 'Test Drive Car' : 'Test Drive Car'}, widget=forms.Select)
    transmission = forms.ChoiceField(choices={'Manual':'Manual', 'Automatic':'Automatic'}, widget=forms.RadioSelect)
    members = forms.ChoiceField(choices={}, widget=forms.SelectMultiple)

    class Meta:
        model = Car
        fields = ['name', 'year', 'km_driven', 'fuel', 'seller_type', 'transmission', 'owner', 'mileage', 'engine', 'max_power', 'seats'] #db fields
        
        labels = {}
        help_texts = {"name": "Some useful help text.",}
        error_messages = {"name": {"max_length": "This writer's name is too long.",},}
        widgets = {}
        exclude = []

############################################################################################################################################
#class InheritalNewModelFormToForms(forms.ModelForm): __init__(self, request, *args, **kwargs): request.session['attr'] = val
class RoleModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    class Meta:
        model = MemberCarRelationship
        fields = ['user', 'house', 'role']
