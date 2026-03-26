from django.shortcuts import render
import requests

# Create your views here.
API_KEY = "e2794cb36af3c4d6abd21d2fa8cd13af"

def home(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST['city']
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather_data  = {
                'city' : data['name'],
                'temperature' : data['main']['temp'],
                'description' : data['weather'][0]['description'],
            }

        else:
            error = "City not found or API error occurred."
    
    return render(request, "home.html", {"weather" : weather_data, "error": error})