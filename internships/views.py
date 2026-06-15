from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Internship, Application
from .forms import InternshipForm, ApplicationForm
from django.contrib.auth.models import Group

def home(request):
    jobs = Internship.objects.all().order_by("-posted_on")
    return render(request, "index.html", {"jobs": jobs})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        role = request.POST.get("role")

        if form.is_valid():
            user = form.save()

            if role:
                group = Group.objects.get(name=role)
                user.groups.add(group)

            messages.success(request, "Account created successfully. Please login.")
            return redirect("login")
        else:
            print(form.errors)  
            messages.error(request, "Registration failed. Please check details.")
    else:
        form = UserCreationForm()

    return render(request, "signup.html", {"form": form})
@login_required
def post_job(request):

    if not request.user.groups.filter(name="Company").exists():
        return redirect("home")

    if request.method == "POST":
        form = InternshipForm(request.POST, request.FILES)
        if form.is_valid():
            internship = form.save(commit=False)
            internship.author = request.user
            internship.save()
            return redirect("home")
    else:
        form = InternshipForm()

    return render(request, "post_job.html", {"form": form})



@login_required
def apply_now(request, pk):
    internship = get_object_or_404(Internship, id=pk)

    if request.method == "POST":
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.internship = internship
            application.save()
            return redirect('application_success')  
    else:
        form = ApplicationForm()

    return render(request, 'apply.html', {'form': form, 'internship': internship})

def application_success(request):
    return render(request, 'application_success.html')
@login_required
def view_applicants(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    applicants = internship.applications.all()
    return render(request, "applicants_list.html", {
        "internship": internship,
        "applicants": applicants
    })


@login_required
def edit_internship(request, pk):
    internship = get_object_or_404(Internship, pk=pk)

    if request.method == "POST":
        form = InternshipForm(request.POST, request.FILES, instance=internship)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = InternshipForm(instance=internship)

    return render(request, "post_job.html", {"form": form})


@login_required
def delete_internship(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    internship.delete()
    return redirect("home")

   