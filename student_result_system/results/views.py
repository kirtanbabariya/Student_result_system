from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Student
from .forms import StudentForm, SearchForm


def student_list(request):
    query = request.GET.get("query", "").strip()
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(roll_no__icontains=query) | Q(name__icontains=query)
        )

    search_form = SearchForm(initial={"query": query})

    context = {
        "students": students,
        "search_form": search_form,
        "total_count": students.count(),
    }
    return render(request, "results/student_list.html", context)


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "results/student_detail.html", {"student": student})


def student_add(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Result for {student.name} added successfully.")
            return redirect("results:student_detail", pk=student.pk)
    else:
        form = StudentForm()

    return render(request, "results/student_form.html", {"form": form, "title": "Add Student Result"})


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"Result for {student.name} updated successfully.")
            return redirect("results:student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(request, "results/student_form.html", {"form": form, "title": "Edit Student Result"})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"Result for {name} deleted.")
        return redirect("results:student_list")
    return render(request, "results/student_confirm_delete.html", {"student": student})
