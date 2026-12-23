from django.shortcuts import render

from . import services
from .forms import TransactionForm

MAIN_FIELDS = ("Amount", "Hour")


def index(request):
    names = services.feature_names()
    prediction = None
    sample_kind = None

    if request.method == "POST":
        form = TransactionForm(request.POST, feature_names=names)
        if form.is_valid():
            features = form.features()
            prediction = services.predict(features)
            sample_kind = services.known_kind(features)
    else:
        kind = request.GET.get("sample")
        if kind in services.SAMPLE_KINDS:
            initial = services.random_sample(kind)["features"]
        else:
            # V1–V28 əl ilə yazıla bilmir, ona görə adi əməliyyatdan doldurulur.
            initial = services.random_sample("normal")["features"]
            initial = {k: v for k, v in initial.items() if k not in MAIN_FIELDS}
        form = TransactionForm(initial=initial, feature_names=names)

    context = {
        "form": form,
        "main_fields": [form[n] for n in MAIN_FIELDS if n in names],
        "pca_fields": [form[n] for n in names if n not in MAIN_FIELDS],
        "prediction": prediction,
        "sample_kind": sample_kind,
    }
    return render(request, "fraud/index.html", context)
