from django.contrib import admin
from .models import (
    Profile, Education, Competition, Certificate,
    Project, Grade, Article, SkillCategory, Skill, ContactMessage
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("基本信息", {"fields": ("name", "title", "avatar")}),
        ("详细介绍", {"fields": ("bio_short", "bio_full")}),
        ("联系方式", {"fields": ("github", "email")}),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("school", "major", "degree", "start_year", "end_year", "gpa", "order")
    list_editable = ("order",)
    fieldsets = (
        ("基本信息", {"fields": ("school", "major", "degree")}),
        ("时间与成绩", {"fields": ("start_year", "end_year", "gpa")}),
        ("其他", {"fields": ("description", "order")}),
    )


@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ("name", "level", "award", "date", "order")
    list_editable = ("order",)
    list_filter = ("level",)


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "date", "order")
    list_editable = ("order",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "tech_stack", "order")
    list_editable = ("order",)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("course_name", "score", "credit", "semester", "order")
    list_editable = ("order",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "order")
    list_editable = ("order",)
    list_filter = ("category",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at", "is_read")
    list_filter = ("is_read",)
    readonly_fields = ("name", "email", "message", "created_at")
