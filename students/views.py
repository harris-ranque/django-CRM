from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Student, Membership

# Create your views here.
@login_required
def dashboard(request):
    membership = (
        Membership.objects.select_related("organisation")
        .filter(user=request.user)
        .first()
    )
    if membership is None:
        students = Student.objects.none()
        organisation = None
    else:
        organisation = membership.organisation
        students = Student.objects.filter(organisation=organisation)
    return render(
        request,
        "students/dashboard.html",
        {
            "students": students,
            "organisation": organisation,
        },
    )
    