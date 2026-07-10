'''
MVC [Model, View, Controller Architecture]
'''

from django.http import HttpResponse
from django.shortcuts import render
import pickle
from django.conf import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
with open(model_path, 'rb') as file:
    model = pickle.load(file)


def home(request):
    prediction = None
    if request.method == "POST":
        num_bhk = request.POST['num_bhk']
        carpet_area = request.POST['carpet_area']
        Floor = request.POST['Floor']
        bathroom = request.POST['bathroom']
        balcony = request.POST['balcony']
        status = request.POST['status']
        transaction = request.POST['transaction']
        furnishing = request.POST['furnishing']
        facing = request.POST['facing']
        ownership = request.POST['ownership']
        location = request.POST['location']

        # print(num_bhk,carpet_area,Floor,bathroom,balcony,status,transaction,furnishing,facing,ownership,location)
        data = [[num_bhk, location, carpet_area, status, Floor, transaction, furnishing, facing, bathroom, balcony, ownership]]

        try:
            prediction = model.predict(data)
            prediction = prediction[0]
        except:
            prediction = None
        
    return render(request, 'index.html', {'prediction' : prediction})