from django.shortcuts import render ,HttpResponse , redirect

# Create your views here.

from .models import Review

from django.shortcuts import render
from django.http import JsonResponse
import pickle

import joblib


model = pickle.load(open("Fake_review.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


# model = joblib.load("fake_review_detector.pkl")


def homepage(request):

     return render(request,"reviews/index.html")



def contactus(request):
    
    return render(request,"reviews/contact.html")
 
   

def predictpart(request):
     
        
    if request.method == "POST":
        review_text = request.POST.get("review_text")
        review_vector = vectorizer.transform([review_text])
        prediction = model.predict(review_vector)[0]


        # prediction=model.predict([review_text])[0]

        print(prediction)


        

        print("Hello this is predictpart ")

        Review.objects.create(
            text=review_text,
            prediction=bool(prediction)
        )
        print(prediction)
        result = "positive" if prediction == 1 else "negative"
        return JsonResponse({"result": result})

    return JsonResponse({"error": "Invalid request"}, status=400)



def dashboard(request):

    total_reviews = Review.objects.count()
    total_real = Review.objects.filter(prediction=True).count()
    total_fake = Review.objects.filter(prediction=False).count()

    context = {
        "total_reviews": total_reviews,
        "total_real": total_real,
        "total_fake": total_fake,
        "reviews": Review.objects.order_by('-created_at')   
    }

    return render(request, "reviews/dashboard.html", context)




def aboutUs(request):

    return render(request,"reviews/aboutproject.html")



  
from django.shortcuts import render
from .models import ReviewURL

 
 
 

 
from django.shortcuts import render
 
import requests, time
from bs4 import BeautifulSoup
 
from .models import Review 
from django.utils import timezone

 

def geturl(request):
    reviews_data = []
    print("Entering geturl")

    if request.method == "POST":
        product_url = request.POST.get("product_url")  
        print("Scraping local product page:", product_url)

  
      
        # print("Deleting old reviews ")
        Review.objects.all().delete()

 


        page = requests.get(product_url, timeout=10)

        soup = BeautifulSoup(page.text, "html.parser")

        
        review_elements = soup.select("div.card-body p.card-text")
        print("Reviews found:", len(review_elements))


        for r in review_elements:
          text = r.get_text(strip=True)
          if text:

                # Convert text to vector using your vectorizer
                review_vector = vectorizer.transform([text])

                # Predict using your ML model
                prediction = model.predict(review_vector)[0]

                 
                Review.objects.create(
                    text=text,
                    prediction=bool(prediction)
            )
          reviews_data.append({"text": text, "prediction": bool(prediction)})

        return redirect("Dashboard")



     

    return render(request, "reviews/geturl.html", {"reviews": reviews_data})

 