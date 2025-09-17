from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

from .models import Blog, User
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import login

# Show blogs to respective Users
# Give access to to edit and delete only to the creator of the blog.

import random
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()


from django.shortcuts import render

def home(request):
    return render(request, "index.html")


def home(request):
    name = "Sarfraz"
    context = {
        'name': name, 
        'email': "sarfraz@gmail.com",
        "age": 24
        }
    return render(request, 'index.html', context)

# python manage.py makemigrations firstApp
# python manage.py migrate
# python manage.py createsuperuser



class SignUpView(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        password = request.POST.get('password')

        print(username, email, password, first_name)

        if username and email and password:
            # Check for duplicate username
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken. Please choose another one.")
                return redirect('signup')

            # Check for duplicate email
            if User.objects.filter(email=email).exists():
                messages.error(request, "Email already registered. Try logging in.")
                return redirect('signup')

            # Use create_user (auto-hashes password)
            user = User.objects.create_user(
                username=username,
                email=email,
                first_name=first_name,
                password=password
            )
            user.save()

            messages.success(request, 'Signup successful! Please log in.')
            return redirect('login')

        messages.error(request, 'All fields are required.')
        return render(request, 'signup.html')

# class SignUpView(View):
#     def get(self, request):
#         return render(request, 'signup.html')

#     def post(self, request):
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         first_name = request.POST.get('first_name')
#         password = request.POST.get('password')
        

#         print(username, email, password, first_name)


#         if username and email and password:
#             user = User.objects.create(
#                 username=username,
#                 email=email,
#                 first_name=first_name,
                
#             )
#             passwrodssss = make_password(password)
#             user.password = passwrodssss
#             user.save()
#             messages.success(request, 'Signup successful! Please log in.')
#             return redirect('login')
#         messages.error(request, 'Try Again.')
#         return render(request, 'signup.html')



        # # send email to email_address
            # subject = 'Welcome to Our Site'
            # from django.core.mail import send_mail
            # #generate random number grom 9999 to 1000000
            # otp = 123456
            # message = f'Hi {first_name}, thank you for registering at our site. Your OTP is {otp}.'
            # send_mail(subject, message, [email])
            # if username == 'ali' and email == 'ali@gmail.com' and password == '12345':
            # else:
            #     messages.error(request, 'Invalid credentials. Please try again.')
            #     return render(request, 'signup.html')
            
        # Handle form submission logic here
        # return redirect('signup')
        
    


class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        print(email, password)

        if email and password:
            user = User.objects.filter(email=email).first()
            if user and check_password(password, user.password):
                login(request, user)
                messages.success(request, 'Login successful!')
                return redirect('dashboard')
        messages.error(request, 'Invalid credentials. Please try again.')
        return render(request, 'login.html')
    

class DashboardView(View):
    def get(self, request):
        # ORM

        blogs = Blog.objects.all()
        print(blogs)
        context = {
            'blogs': blogs
        }
        return render(request, 'dashboard.html', context)
    



class BloDetailView(View):
    def get(self, request, *args, **kwargs):
        print(request)
        dddd = kwargs.get('id')
        print(id)
         # ORM
        blog = Blog.objects.filter(id=dddd).first()
        print(blog, "::::::::::::::::::")
        context = {
            'blog': blog
        }
        return render(request, 'blog_detail.html', context)
    


class CreateBlogView(View):
    def get(self, request):
        return render(request, 'create_blog.html')

    def post(self, request):
        titler = request.POST.get('title')
        desscriptioner = request.POST.get('desscription')
        blog_image = request.FILES.get('blog_image')
        Blog.objects.create(
            title=titler,
            desscription=desscriptioner,
            blog_image=blog_image,
            author=request.user
        )

        messages.success(request, 'Blog created successfully!')
        return redirect('dashboard')



class EditBlogView(View):
    def get(self, request, *args, **kwargs):
        id = kwargs.get('id')
        blog = Blog.objects.filter(id=id).first()
        context = {
            'blog': blog
        }
        return render(request, 'update-blog.html', context)

    def post(self, request, *args, **kwargs):
        id = kwargs.get('id')
        title = request.POST.get('title')
        desscription = request.POST.get('desscription')
        blog_image = request.FILES.get('blog_image')

        blog = Blog.objects.filter(id=id).first()
        blog.title = title
        blog.desscription = desscription
        if blog_image:
            blog.blog_image = blog_image
        blog.save()

        messages.success(request, 'Blog updated successfully!')
        return redirect('dashboard')
    

def delete_blog(request, *args, **kwargs):
    id = kwargs.get('id')
    blog = Blog.objects.filter(id=id).first()
    if blog:
        blog.delete()
        messages.success(request, 'Blog deleted successfully!')
    else:
        messages.error(request, 'Blog not found.')
    return redirect('dashboard')





# make a page and ad a email in it 
# check if user exist
# render to a nrew page in which he can update password
# add fields password and confirm make_password
# make password of the user 
# user.ssave()
# render to login page


# Step 1: Forgot Password (enter email)
def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        try:
            user = User.objects.get(email=email)
            otp = str(random.randint(100000, 999999))  # 6-digit OTP

            # Store in session
            request.session['reset_email'] = email
            request.session['reset_otp'] = otp

            # Send OTP (prints in console)
            send_mail(
                "Your Password Reset OTP",
                f"Your OTP is {otp}",
                "noreply@example.com",
                [email],
                fail_silently=False,
            )

            messages.success(request, "OTP sent! Check your console.")
            return redirect("verify_otp")

        except User.DoesNotExist:
            messages.error(request, "No account found with this email.")
    return render(request, "forgot_password.html")


# Step 2: Verify OTP
def verify_otp(request):
    if request.method == "POST":
        otp = request.POST.get("otp")
        if otp == request.session.get("reset_otp"):
            return redirect("reset_password")
        else:
            messages.error(request, "Invalid OTP. Try again.")
    return render(request, "verify_otp.html")


# Step 3: Reset Password
def reset_password(request):
    if request.method == "POST":
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect("reset_password")

        email = request.session.get("reset_email")
        user = User.objects.get(email=email)
        user.set_password(password)  # hashes password
        user.save()

        messages.success(request, "Password reset successful! Please login.")
        return redirect("login")

    return render(request, "reset_password.html")