from django.http import HttpResponseBadRequest
from django.shortcuts import render

from . import services
from .forms import SampleForm


def index(request):
    sample = prediction = reasons = None

    if request.method == "POST":
        form = SampleForm(request.POST)
        if not form.is_valid():
            return HttpResponseBadRequest("Nümunə seçilməyib.")
        try:
            sample = services.get_sample(form.cleaned_data["sample_id"])
        except ValueError:
            return HttpResponseBadRequest("Belə nümunə yoxdur.")
        prediction = services.predict(sample["features"])
        reasons = services.explain(sample["features"])
    elif request.GET.get("sample") in services.SAMPLE_KINDS:
        sample = services.random_sample(request.GET["sample"])

    context = {
        "sample": sample,
        "prediction": prediction,
        "reasons": reasons,
    }
    return render(request, "fraud/index.html", context)
