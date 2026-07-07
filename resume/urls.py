from django.urls import path
from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("articles/<int:pk>/", views.ArticleDetailView.as_view(), name="article_detail"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("manage/", views.ManageView.as_view(), name="manage"),
    path("manage/<str:model_name>/create/", views.ItemCreateView.as_view(), name="item_create"),
    path("manage/<str:model_name>/<int:pk>/update/", views.ItemUpdateView.as_view(), name="item_update"),
    path("manage/<str:model_name>/<int:pk>/delete/", views.ItemDeleteView.as_view(), name="item_delete"),
    path("export/resume/", views.ResumeExportView.as_view(), name="resume_export"),
    path("htx/edit-profile/", views.HtmxEditProfile.as_view(), name="htmx_edit_profile"),
    path("htx/edit-item/", views.HtmxEditItem.as_view(), name="htmx_edit_item"),
]
