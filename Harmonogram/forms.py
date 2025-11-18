from django import forms
from .models import Rezerwacja

class RezerwacjaForm(forms.ModelForm):
    class Meta:
        model = Rezerwacja
        fields = '__all__'
        widgets = {
            'DATA': forms.DateInput(attrs={'type': 'date'}),
            'GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'TOR_NR1_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'TOR_NR2_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'TOR_NR3_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'CYMBER_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'BILARD_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
            'SALA_CAT_GODZINA': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        # Model ma już własną walidację w clean()
        try:
            self.instance.clean()
        except forms.ValidationError as e:
            raise forms.ValidationError(e)
        return cleaned_data
