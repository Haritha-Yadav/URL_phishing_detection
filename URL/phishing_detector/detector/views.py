from django.shortcuts import render
from .utils import predict_url
from .models import URLCheck


def home(request):
    prediction = None
    reasons = []
    confidence = None
    url = ""

    if request.method == "POST":
        url = request.POST.get("url")

        prediction, reasons, confidence = predict_url(url)

        result_text = "Phishing" if prediction == 1 else "Legitimate"

        URLCheck.objects.create(
            url=url,
            prediction=result_text
        )
    

    return render(request, "home.html", {
        "prediction": prediction,
        "reasons": reasons,
        "confidence": confidence,
        "url": url
    })