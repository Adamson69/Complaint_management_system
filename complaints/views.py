from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Complaint, COMPLAINT_CATEGORIES, ComplaintComment, Notification
from .forms import ComplaintForm
from .forms import StudentRegistrationForm, StaffRegistrationForm

# Student Registration
def register_student(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = "student"   # force role to student
            user.save()
            login(request, user)
            return redirect("student_dashboard")
    else:
        form = StudentRegistrationForm()
    return render(request, "registration/register_student.html", {"form": form})

# Staff Registration
def register_staff(request):
    if request.method == "POST":
        form = StaffRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = "staff"   # force role to staff
            user.save()
            login(request, user)
            return redirect("staff_dashboard")
    else:
        form = StaffRegistrationForm()
    return render(request, "registration/register_staff.html", {"form": form})

# ---------------- Student Views ----------------
@login_required
def student_dashboard(request):
    # Shows basic dashboard info
    return render(request, "complaints/student_dashboard.html")

@login_required
def file_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.student = request.user
            complaint.save()
            messages.success(request, "Complaint filed successfully!")
            return redirect("complaints:my_complaints")
    else:
        form = ComplaintForm()
    return render(request, "complaints/file_complaint.html", {"form": form})

@login_required
def my_complaints(request):
    complaints = Complaint.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "complaints/my_complaints.html", {"complaints": complaints})


# ---------------- Staff Views ----------------
@login_required
def staff_dashboard(request):
    return render(request, "complaints/staff_dashboard.html")

@login_required
def staff_complaints(request):
    complaints = Complaint.objects.filter(status="pending").order_by("-created_at")
    return render(request, "complaints/staff_complaints.html", {"complaints": complaints})

@login_required
def assigned_complaints(request):
    complaints = Complaint.objects.filter(staff=request.user).order_by("-created_at")
    return render(request, "complaints/assigned_complaints.html", {"complaints": complaints})

@login_required
def staff_reports(request):
    # Placeholder for staff reports page
    return render(request, "complaints/staff_reports.html")

@login_required
def staff_resolve_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    complaint.status = "resolved"
    complaint.save()

    Notification.objects.create(
        user=complaint.student,
        message=f"Your complaint '{complaint.title}' has been resolved by staff."
    )
    messages.success(request, f"Complaint '{complaint.title}' resolved.")
    return redirect("complaints:assigned_complaints")

@login_required
def respond_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    if request.method == "POST":
        response = request.POST.get("response")
        complaint.response = response
        complaint.status = "in_progress"
        complaint.staff = request.user
        complaint.save()

        Notification.objects.create(
            user=complaint.student,
            message=f"Your complaint '{complaint.title}' has been updated by staff."
        )
        messages.success(request, "Response submitted!")
        return redirect("complaints:staff_dashboard")
    return render(request, "complaints/respond_complaint.html", {"complaint": complaint})


# ---------------- Admin Views ----------------
@login_required
def admin_dashboard(request):
    return render(request, "complaints/admin_dashboard.html")

@login_required
def user_management(request):
    users = User.objects.all()
    return render(request, "complaints/user_management.html", {"users": users})

@login_required
def all_complaints(request):
    complaints = Complaint.objects.all().order_by("-created_at")
    return render(request, "complaints/all_complaints.html", {"complaints": complaints})

@login_required
def admin_reports(request):
    # Placeholder for admin reports page
    return render(request, "complaints/admin_reports.html")

@login_required
def assign_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    if request.method == "POST":
        staff_id = request.POST.get("staff_id")
        staff_user = get_object_or_404(User, id=staff_id)
        complaint.staff = staff_user
        complaint.status = "in_progress"
        complaint.save()
        messages.success(request, f"Complaint '{complaint.title}' assigned to {staff_user.username}.")
        return redirect("complaints:all_complaints")
    staff_users = User.objects.filter(is_staff=True)
    return render(request, "complaints/assign_complaint.html", {"complaint": complaint, "staff_users": staff_users})


# ---------------- Common Views ----------------
@login_required
def complaint_detail(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    comments = complaint.comments.all().order_by("created_at")
    if request.method == "POST":
        comment_text = request.POST.get("comment")
        if comment_text:
            ComplaintComment.objects.create(
                complaint=complaint, user=request.user, comment=comment_text
            )
            messages.success(request, "Comment added!")
            return redirect("complaints:complaint_detail", complaint_id=complaint.id)
    return render(request, "complaints/complaint_detail.html", {"complaint": complaint, "comments": comments})


@login_required
def mark_notification_read(request, notification_id):
    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect(request.META.get("HTTP_REFERER", "complaints:student_dashboard"))
