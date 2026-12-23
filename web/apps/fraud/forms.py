from django import forms

from .services import SAMPLE_KINDS


class TransactionForm(forms.Form):
    sample_kind = forms.ChoiceField(
        choices=[("", "")] + [(k, k) for k in SAMPLE_KINDS],
        required=False,
        widget=forms.HiddenInput,
    )

    def __init__(self, *args, feature_names: list[str], **kwargs):
        super().__init__(*args, **kwargs)
        self.feature_names = feature_names
        for name in feature_names:
            self.fields[name] = self._make_field(name)

    @staticmethod
    def _make_field(name: str) -> forms.FloatField:
        widget = forms.NumberInput(attrs={"step": "any"})
        if name == "Amount":
            return forms.FloatField(label="Məbləğ (€)", min_value=0, widget=widget)
        if name == "Hour":
            return forms.FloatField(
                label="Günün saatı (0–23)", min_value=0, max_value=23, widget=widget
            )
        return forms.FloatField(label=name, widget=widget)

    def features(self) -> dict[str, float]:
        return {name: self.cleaned_data[name] for name in self.feature_names}
