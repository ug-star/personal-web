from django import forms

from .models import (
    Article,
    Certificate,
    Competition,
    Education,
    Grade,
    Profile,
    Project,
    Skill,
    SkillCategory,
)


class BaseStyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs["class"] = "form-check-input"
                continue
            if isinstance(widget, forms.FileInput):
                widget.attrs["class"] = "form-control"
                continue
            widget.attrs["class"] = "form-control"
            if field.help_text:
                widget.attrs["placeholder"] = field.help_text


class ProfileForm(BaseStyledModelForm):
    class Meta:
        model = Profile
        fields = ["name", "title", "bio_short", "bio_full", "avatar", "github", "email"]
        widgets = {
            "bio_short": forms.Textarea(attrs={"rows": 3}),
            "bio_full": forms.Textarea(attrs={"rows": 6}),
        }


class EducationForm(BaseStyledModelForm):
    class Meta:
        model = Education
        fields = ["school", "major", "degree", "start_year", "end_year", "gpa", "description", "order"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class CompetitionForm(BaseStyledModelForm):
    class Meta:
        model = Competition
        fields = ["name", "level", "award", "date", "description", "order"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }


class CertificateForm(BaseStyledModelForm):
    class Meta:
        model = Certificate
        fields = ["name", "issuer", "date", "image", "order"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}


class ProjectForm(BaseStyledModelForm):
    class Meta:
        model = Project
        fields = ["name", "tech_stack", "description", "github_url", "demo_url", "order"]
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}


class GradeForm(BaseStyledModelForm):
    class Meta:
        model = Grade
        fields = ["course_name", "score", "credit", "semester", "order"]


class SkillCategoryForm(BaseStyledModelForm):
    class Meta:
        model = SkillCategory
        fields = ["name", "order"]


class SkillForm(BaseStyledModelForm):
    class Meta:
        model = Skill
        fields = ["category", "name", "proficiency", "order"]
        widgets = {"proficiency": forms.NumberInput(attrs={"min": 0, "max": 100})}


class ArticleForm(BaseStyledModelForm):
    class Meta:
        model = Article
        fields = ["title", "content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 10})}
