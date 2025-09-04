from django.urls import path
from .views import home, SignupView, LoginView, DashboardView, blog_list, blog_detail

urlpatterns = [
    path("", home, name="home"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", LoginView.as_view(), name="login"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),

    # Blog routes
    path("blogs/", blog_list, name="blog_list"),
    path("blogs/<int:pk>/", blog_detail, name="blog_detail"),  # ✅ FIXED
]
