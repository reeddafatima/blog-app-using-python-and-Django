from django.urls import path
from .views import (
    home, SignUpView, LoginView, DashboardView,
    BloDetailView, CreateBlogView, EditBlogView, delete_blog,
    forgot_password, verify_otp, reset_password
)

urlpatterns = [
    path('', home, name='home'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('blog-detail/<int:id>', BloDetailView.as_view(), name='blog-detail'),
    path('create-blog/', CreateBlogView.as_view(), name='create-blog'),
    path('update-blog/<int:id>', EditBlogView.as_view(), name='update-blog'),
    path('delete-blog/<int:id>', delete_blog, name='delete-blog'),

    # password reset related urls
    path("forgot-password/", forgot_password, name="forgot_password"),
    path("verify-otp/", verify_otp, name="verify_otp"),
    path("reset-password/", reset_password, name="reset_password"),
]