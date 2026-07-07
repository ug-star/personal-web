from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "个人履历管理后台"
admin.site.site_title = "个人履历"
admin.site.index_title = "欢迎使用个人履历管理系统"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("resume.urls")),
]

if settings.DEBUG or getattr(settings, "SERVE_MEDIA", False):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
