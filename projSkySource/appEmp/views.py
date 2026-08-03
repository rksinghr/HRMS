from django.contrib import messages
from .models import empProfile
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from .forms import EmployeeForm, ProfileFormAdmin

@login_required
def empList_view(request):
    objects = empProfile.objects.values("id","user__first_name", "user__last_name", "phone_number", "uuid")

    return render(request, "appEmp/empList.html", {"objects": objects})

@login_required
def profileDetail_view(request, uuid):
    employee = get_object_or_404(empProfile, uuid=uuid)

    if request.method == "POST":
        form = ProfileFormAdmin(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("editProfile", uuid=employee.uuid)
    else:
        form = ProfileFormAdmin(instance=employee)

    return render(
        request,
        "appEmp/profile.html",
        {
            "employee": employee,
            "form": form,
        },
    )

@login_required
def empProfile_view(request):
    profile, created = empProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("myProfile")
    else:
        form = EmployeeForm(instance=profile)
    return render(request, "appEmp/profile.html",
        {"form": form, "profile": profile, "created": created},
    )