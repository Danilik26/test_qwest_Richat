from django import forms


class LoginUserForm(forms.Form):
    username = forms.CharField()
    password1 = forms.CharField(widget = forms.PasswordInput())
    password2 = forms.CharField(widget = forms.PasswordInput())

    def clean_password(self):
        if self.cleaned_data["password1"] == self.cleaned_data["password2"]:
            return True
        return False
