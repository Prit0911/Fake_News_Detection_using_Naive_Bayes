from django.shortcuts import render
from .ml_models.model_loader import model
# Create your views here.

def home(req):
    prediction = None 
    if req.method == "POST":
        text = req.POST.get("text")
        if text: 
            prediction = model.predict([text])[0]
            prediction = "Real News" if prediction == 1 else "Fake News"
    return render(req,"home.html",{"prediction":prediction})