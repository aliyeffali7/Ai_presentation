from django.shortcuts import render

from . import services
from .forms import TransactionForm

MAIN_FIELDS = ("Amount", "Hour")


def index(request):
    names = services.feature_names()
    prediction = None
    sample_kind = ""

    if request.method == "POST":
        form = TransactionForm(request.POST, feature_names=names)
        if form.is_valid():
            prediction = services.predict(form.features())
            sample_kind = form.cleaned_data["sample_kind"]
    else:
        initial = {}
        kind = request.GET.get("sample")
        if kind in services.SAMPLE_KINDS:
            sample = services.random_sample(kind)
            initial = {**sample["features"], "sample_kind": kind}
        form = TransactionForm(initial=initial, feature_names=names)

    context = {
        "form": form,
        "main_fields": [form[n] for n in MAIN_FIELDS if n in names],
        "pca_fields": [form[n] for n in names if n not in MAIN_FIELDS],
        "prediction": prediction,
        "sample_kind": sample_kind,
    }
    return render(request, "fraud/index.html", context)
