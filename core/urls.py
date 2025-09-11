# from django.urls import path
# from .views import (
#     home,
#     SignupView,
#     LoginView,
#     DashboardView,
#     blog_list,
#     blog_detail,
#     CreateBlogView,
#     logout_view,
# )

# urlpatterns = [
#     # Core routes
#     path("", home, name="home"),
#     path("signup/", SignupView.as_view(), name="signup"),
#     path("login/", LoginView.as_view(), name="login"),
#     path("logout/", logout_view, name="logout"),
#     path("dashboard/", DashboardView.as_view(), name="dashboard"),

#     # Blog routes
#     path("blogs/", blog_list, name="blog_list"),
#     path("blogs/<int:pk>/", blog_detail, name="blog_detail"),
#     path("create-blog/", CreateBlogView.as_view(), name="create_blog"),
# ]

from django.urls import path
from .views import (
    home,
    SignupView,
    LoginView,
    DashboardView,
    blog_list,
    blog_detail,
    CreateBlogView,
    update_blog,
    delete_blog,
    logout_view,
)

urlpatterns = [
    # Core routes
    path("", home, name="home"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", logout_view, name="logout"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),

    # Blog routes
    path("blogs/", blog_list, name="blog-list"),
    path("blogs/create/", CreateBlogView.as_view(), name="create-blog"),
    path("blogs/<int:pk>/", blog_detail, name="blog_detail"),
    path("blogs/<int:id>/update/", update_blog, name="update-blog"),
    path("blogs/<int:id>/delete/", delete_blog, name="delete-blog"),
]
