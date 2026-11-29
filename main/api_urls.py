from django.urls import path
from rest_framework.authtoken import views as authtoken_views

from main import api_views

app_name = "api"

urlpatterns = [
    path("auth/token/", authtoken_views.obtain_auth_token, name="api_token_auth"),
    path("auth/logout/", api_views.api_logout, name="api_logout"),
    
    path("projects/", api_views.project_list, name="project-list"),
    path("projects/<uuid:project_id>/", api_views.project_detail, name="project-detail"),
    path("projects/<uuid:project_id>/star/", api_views.project_star, name="project-star"),

    path("experience/", api_views.experience_list, name="experience-list"),
    path("experience/<uuid:experience_id>/", api_views.experience_detail, name="experience-detail"),
    path("experience/<uuid:experience_id>/star/", api_views.experience_star, name="experience-star"),

    path("education/", api_views.education_list, name="education-list"),
    path("education/<uuid:education_id>/", api_views.education_detail, name="education-detail"),
    path("education/<uuid:education_id>/star/", api_views.education_star, name="education-star"),

    path("portfolio/", api_views.portfolio_list, name="portfolio-list"),
    path("portfolio/<uuid:project_id>/", api_views.portfolio_detail, name="portfolio-detail"),
    path("portfolio/<uuid:project_id>/star/", api_views.portfolio_star, name="portfolio-star"),
    path("portfolio/<uuid:project_id>/items/", api_views.portfolio_item_list, name="portfolio-item-list"),
    path("portfolio/<uuid:project_id>/items/<int:item_id>/", api_views.portfolio_item_detail, name="portfolio-item-detail"),
]
