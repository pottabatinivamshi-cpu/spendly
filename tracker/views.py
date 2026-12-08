
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Expense

def login_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("/dashboard")
        else:
            messages.error(request, "Invalid credentials!")

    return render(request, "login.html")


@login_required
@login_required
def dashboard(request):
    # calculate monthly expenses
    expenses = Expense.objects.filter(user=request.user)
    total_monthly = sum(e.amount for e in expenses)

    # take latest 5 expenses
    recent = expenses.order_by('-date')[:5]

    return render(request, "dashboard.html", {
        "total_monthly": total_monthly,
        "recent": recent
    })


@login_required
def add_expense(request):
    if request.method == "POST":
        name = request.POST["name"]
        amount = request.POST["amount"]

        Expense.objects.create(
            name=name,
            amount=amount,
            user=request.user
        )

        messages.success(request, "Expense successfully added!")
        return redirect("add_expense")

    return render(request, "add_expense.html")


@login_required
def expenses_list(request):
    expenses = Expense.objects.filter(user=request.user)
    return render(request, "expenses_list.html", {"expenses": expenses})


def logout_user(request):
    logout(request)
    return redirect("login")


