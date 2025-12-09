from django.shortcuts import render
from django.http import HttpResponse, FileResponse
import os

# Home Page
def home(request):
    return render(request, 'home.html')

# About Page
def about(request):
    return render(request, 'about.html')

# Projects Page
def projects(request):
    projects_show = [
        {"title": "Crop Disease Detection", "path": "images/crop disease frontend.png"},
        {"title": "Quran Application", "path": "images/quran app.jpg"},
        {"title": "Smart Bus Route And Tracking", "path": "images/smartbus.png"},
        {"title": "Labour Hiring", "path": "images/labour_hiring.PNG"},
    ]
    return render(request, 'projects.html', {"projects_show": projects_show})

# Experience Page
def experience(request):
    experience_list = [
        {"company": "DevelopersHub Corporation", "position": "Front-End development Intern"},
        {"company": "The Tech Fury", "position": "Full Stack Development Intern"},
        {"company": "App Devs Solutions", "position": "Mobile Application Development Intern"},
    ]
    return render(request, 'experience.html', {"experience": experience_list})

# Certificate Page
def certificate(request):
    return render(request, 'certificate.html')

# Contact Page
def contact(request):
    return render(request, 'contact.html')

# ✅ Resume Page - Serve Latest CV Correctly
def resume(request):
    # Absolute path to latest CV
    resume_path = r"D:\University\CVS\Muhammad Abubakar CV.pdf"

    if os.path.exists(resume_path):
        # FileResponse ensures latest file, correct download
        return FileResponse(
            open(resume_path, 'rb'),
            as_attachment=True,
            filename="Muhammad Abubakar CV.pdf"
        )
    else:
        return HttpResponse("Resume not found", status=404)
