from django import forms


class SampleForm(forms.Form):
    sample_id = forms.IntegerField(min_value=0)
