from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from core.models import Blog


# Home page
def home(request):
    return render(request, 'index.html')


# ✅ Signup page using User model
class SignupView(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "signup.html", {"msg": "Passwords do not match!"})

        # Check if username or email already exists
        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"msg": "Username already taken!"})
        if User.objects.filter(email=email).exists():
            return render(request, "signup.html", {"msg": "Email already registered!"})

        # Create the user
        User.objects.create(
            username=username,
            email=email,
            password=make_password(password)  # hash password before saving
        )

        return redirect("login")


# ✅ Login page using User model
class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Find user by email
            user = User.objects.get(email=email)

            # Check password
            if check_password(password, user.password):
                return redirect("dashboard")
            else:
                return render(request, "login.html", {"msg": "Invalid password!"})
        except User.DoesNotExist:
            return render(request, "login.html", {"msg": "User not found!"})


# ✅ Dashboard page (Users + Blogs)
class DashboardView(View):
    def get(self, request):
        # Demo user list (static for now)
        users = [
            {"name": "Rida", "age": 25, "email": "rida@example.com", "number": "1234567890", "password": "12345"},
            {"name": "Ali", "age": 28, "email": "ali@example.com", "number": "9876543210", "password": "abcde"},
            {"name": "Sara", "age": 22, "email": "sara@example.com", "number": "555666777", "password": "pass123"},
        ]

        # Fetch all blogs from DB
        blogs = Blog.objects.all().order_by('-created_at')

        context = {
            "users": users,
            "blogs": blogs
        }
        return render(request, "dashboard.html", context)


# ✅ Blog list view
def blog_list(request):
    blogs = Blog.objects.all().order_by("-created_at")
    return render(request, "blog_list.html", {"blogs": blogs})


# ✅ Blog detail view
def blog_detail(request, pk):
    # blog = get_object_or_404(Blog, pk=pk)
    return render(request, "blog_detail.html")
