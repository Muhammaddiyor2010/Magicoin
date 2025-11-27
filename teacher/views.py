from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render

from home.models import Coins, Group, User
from home.utils import get_student, get_teacher
from django.contrib import messages


def teacher_login(request):
    if request.method == "GET":
        return render(request, "teacher_login.html")

    elif request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = authenticate(request=request, username=username, password=password)

            if user is not None and user.is_teacher:
                login(request, user)
                messages.success(request, "Muvaffaqiyatli login qildingiz!")
                print("teacher logged in")
                return redirect("homepage")
            elif user is not None and user.is_student:
                messages.error(
                    request, "Siz teacher emassiz! Student login dan foydalaning."
                )
                print("user is a student")
                return render(request, "student_login.html")
            else:
                messages.error(request, "Username yoki parol noto'g'ri!")
                print("parol noto'g'ri")
                return render(request, "teacher_login.html")
        except Exception as e:
            messages.error(request, "Xatolik yuz berdi!")
            print(f"Error: {e}")
            return render(request, "teacher_login.html")


def addcoin(request, id):
    student = User.objects.get(id=id)
    coin, created = Coins.objects.get_or_create(student=student, defaults={"count": 0})

    # Safely parse incoming values (missing or non-int -> 0)
    try:
        miqdorPlus = int(request.POST.get("statusplus") or 0)
    except (TypeError, ValueError):
        miqdorPlus = 0

    try:
        miqdorMinus = int(request.POST.get("statusminus") or 0)
    except (TypeError, ValueError):
        miqdorMinus = 0

    guruhid = request.POST.get("guruhid")

    print(miqdorMinus)
    print(type(miqdorMinus))

    print(miqdorPlus)
    print(type(miqdorPlus))

    if miqdorPlus:
        coin.amount = coin.amount + miqdorPlus
        coin.save()
        messages.success(request, f"{miqdorPlus} coin qo'shildi.")
    elif miqdorMinus:
        # prevent negative totals
        new_total = coin.amount - miqdorMinus
        if new_total < 0:
            coin.amount = 0
        else:
            coin.amount = new_total
        coin.save()
        messages.success(request, f"{miqdorMinus} coin olib tashlandi.")

    return redirect("group", guruhid)


def group(request, id):
    context = get_teacher(request)
    group_detail = Group.objects.get(id=id)

    context["group_detail"] = group_detail

    return render(request, "group_detail.html", context=context)


def t_students(request, id):
    context = get_teacher(request)
    group_detail = Group.objects.get(id=id)

    context["group_detail"] = group_detail

    return render(request, "teacher_students.html", context=context)

