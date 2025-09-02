from django.shortcuts import render, redirect
from django.views import View
from app1.form import MovieForm
from django import forms
from .models import Movie   # make sure you have a Movie model in models.py

class Movielist(View):
    def get(self,request):
        m=Movie.objects.all()
        print(m)
        return render(request,'list.html',{'movies':m})
class Addmovie(View):
    def post(self,request):
        form_instance=MovieForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('list')
    def get(self,request):
        form_instance=MovieForm()
        return render(request,'add.html',{'form':form_instance})
