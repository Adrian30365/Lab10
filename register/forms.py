from django import forms
from .models import Registration


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['course', 'first_name', 'last_name', 'phone', 'email', 'gdpr_consent']

    def clean_gdpr_consent(self):
        consent = self.cleaned_data.get('gdpr_consent')
        if not consent:
            raise forms.ValidationError('Zgoda RODO jest wymagana.')
        return consent
