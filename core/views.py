# from django.shortcuts import render, redirect, get_object_or_404
# from django.views import View
# from django.contrib.auth.models import User
# from django.contrib.auth.hashers import make_password, check_password
# from django.contrib.auth import logout
# from django.contrib import messages
# from core.models import Blog


# # ✅ Home page
# def home(request):
#     return render(request, "index.html")


# # ✅ Signup page
# class SignupView(View):
#     def get(self, request):
#         return render(request, "signup.html")

#     def post(self, request):
#         username = request.POST.get("username")
#         email = request.POST.get("email")
#         password = request.POST.get("password")
#         confirm_password = request.POST.get("confirm_password")

#         # Validation checks
#         if password != confirm_password:
#             return render(request, "signup.html", {"msg": "Passwords do not match!", "status": "error"})

#         if User.objects.filter(username=username).exists():
#             return render(request, "signup.html", {"msg": "Username already taken!", "status": "error"})

#         if User.objects.filter(email=email).exists():
#             return render(request, "signup.html", {"msg": "Email already registered!", "status": "error"})

#         # Create user
#         User.objects.create(
#             username=username,
#             email=email,
#             password=make_password(password)
#         )

#         messages.success(request, "Signup successful! Please log in.")
#         return redirect("login")


# # ✅ Login page
# class LoginView(View):
#     def get(self, request):
#         return render(request, "login.html")

#     def post(self, request):
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         try:
#             user = User.objects.get(email=email)
#             if check_password(password, user.password):
#                 request.session["user_id"] = user.id  # store user in session
#                 return redirect("dashboard")
#             else:
#                 return render(request, "login.html", {"msg": "Invalid password!", "status": "error"})
#         except User.DoesNotExist:
#             return render(request, "login.html", {"msg": "User not found!", "status": "error"})


# # ✅ Logout
# def logout_view(request):
#     logout(request)
#     return redirect("login")


# # ✅ Dashboard
# class DashboardView(View):
#     def get(self, request):
#         user_id = request.session.get("user_id")
#         if not user_id:
#             return redirect("login")

#         user = User.objects.get(id=user_id)
#         blogs = Blog.objects.filter().order_by("-created_at")  # all blogs (or filter by author=user)

#         context = {
#             "user": user,
#             "blogs": blogs,
#         }
#         return render(request, "dashboard.html", context)


# ✅ Blog list
# def blog_list(request):
#     blogs = Blog.objects.all().order_by("-created_at")
#     return render(request, "blog-list.html", {"blogs": blogs})


# # ✅ Blog detail
# def blog_detail(request, pk):
#     blog = get_object_or_404(Blog, pk=pk)
#     return render(request, "blog-detail.html", {"blog": blog})


# # ✅ Create blog (class-based)
# class CreateBlogView(View):
#     def get(self, request):
#         return render(request, "create-blog.html")

#     def post(self, request):
#         title = request.POST.get("title")
#         description = request.POST.get("description")
#         blog_image = request.FILES.get("blog_image")

#         if not title or not description:
#             return render(request, "create-blog.html", {"msg": "All fields are required!", "status": "error"})

#         Blog.objects.create(
#             title=title,
#             description=description,
#             blog_image=blog_image
#         )

#         messages.success(request, "Blog created successfully!")
#         return redirect("dashboard")


from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import logout
from django.contrib import messages
from core.models import Blog


# ✅ Home page
def home(request):
    return render(request, "index.html")


# ✅ Signup page
class SignupView(View):
    def get(self, request):
        return render(request, "signup.html")

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Validation checks
        if password != confirm_password:
            return render(request, "signup.html", {"msg": "Passwords do not match!", "status": "error"})

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"msg": "Username already taken!", "status": "error"})

        if User.objects.filter(email=email).exists():
            return render(request, "signup.html", {"msg": "Email already registered!", "status": "error"})

        # Create user
        User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        messages.success(request, "Signup successful! Please log in.")
        return redirect("login")


# ✅ Login page
class LoginView(View):
    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
            if check_password(password, user.password):
                request.session["user_id"] = user.id  # store user in session
                return redirect("dashboard")
            else:
                return render(request, "login.html", {"msg": "Invalid password!", "status": "error"})
        except User.DoesNotExist:
            return render(request, "login.html", {"msg": "User not found!", "status": "error"})


# ✅ Logout
def logout_view(request):
    logout(request)
    return redirect("login")


# ✅ Dashboard
class DashboardView(View):
    def get(self, request):
        user_id = request.session.get("user_id")
        if not user_id:
            return redirect("login")

        user = User.objects.get(id=user_id)
        blogs = Blog.objects.all().order_by("-created_at")

        context = {
            "user": user,
            "blogs": blogs,
        }
        return render(request, "dashboard.html", context)


# ✅ Blog list (optional, if you want a public blog list page)
def blog_list(request):
    blogs = Blog.objects.all().order_by("-created_at")
    return render(request, "blog-list.html", {"blogs": blogs})


# ✅ Blog detail
def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, "blog_detail.html", {"blog": blog})


# ✅ Create blog (class-based)
class CreateBlogView(View):
    def get(self, request):
        return render(request, "create-blog.html")

    def post(self, request):
        title = request.POST.get("title")
        description = request.POST.get("description")
        blog_image = request.FILES.get("blog_image")

        if not title or not description:
            return render(request, "create-blog.html", {"msg": "All fields are required!", "status": "error"})

        Blog.objects.create(
            title=title,
            description=description,
            blog_image=blog_image
        )

        messages.success(request, "Blog created successfully!")
        return redirect("dashboard")


# ✅ Update blog (function-based)
def update_blog(request, id):
    blog = get_object_or_404(Blog, id=id)

    if request.method == "POST":
        blog.title = request.POST.get("title")
        blog.description = request.POST.get("description")

        if request.FILES.get("blog_image"):
            blog.blog_image = request.FILES.get("blog_image")

        blog.save()
        messages.success(request, "Blog updated successfully!")
        return redirect("dashboard")

    return render(request, "update-blog.html", {"blog": blog})


# ✅ Delete blog (function-based)
def delete_blog(request, id):
    blog = Blog.objects.filter(id=id).first()
    if blog:
        blog.delete()
        messages.success(request, "Blog deleted successfully!")
    else:
        messages.error(request, "Blog not found!")
    return redirect("dashboard")
