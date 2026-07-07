import markdown as md_lib
from django.contrib import messages
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import DetailView, ListView, View

from .forms import (
    ArticleForm,
    CertificateForm,
    CompetitionForm,
    EducationForm,
    GradeForm,
    ProfileForm,
    ProjectForm,
    SkillCategoryForm,
    SkillForm,
)
from .models import (
    Article,
    Certificate,
    Competition,
    ContactMessage,
    Education,
    Grade,
    Profile,
    Project,
    Skill,
    SkillCategory,
)


MODEL_CONFIG = {
    "education": {
        "model": Education,
        "form": EducationForm,
        "label": "教育背景",
        "anchor": "education",
    },
    "competition": {
        "model": Competition,
        "form": CompetitionForm,
        "label": "竞赛经历",
        "anchor": "competitions",
    },
    "certificate": {
        "model": Certificate,
        "form": CertificateForm,
        "label": "证书资质",
        "anchor": "certificates",
    },
    "project": {
        "model": Project,
        "form": ProjectForm,
        "label": "项目作品",
        "anchor": "projects",
    },
    "grade": {
        "model": Grade,
        "form": GradeForm,
        "label": "成绩单",
        "anchor": "grades",
    },
    "skill-category": {
        "model": SkillCategory,
        "form": SkillCategoryForm,
        "label": "技能分类",
        "anchor": "skills",
    },
    "skill": {
        "model": Skill,
        "form": SkillForm,
        "label": "技能",
        "anchor": "skills",
    },
    "article": {
        "model": Article,
        "form": ArticleForm,
        "label": "个人随笔",
        "anchor": "articles",
    },
}


def get_site_context():
    return {
        "profile": Profile.objects.first(),
        "education_list": Education.objects.all(),
        "competition_list": Competition.objects.all(),
        "certificate_list": Certificate.objects.all(),
        "project_list": Project.objects.all(),
        "grade_list": Grade.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skill_set").all(),
    }


class HomeView(ListView):
    template_name = "index.html"
    context_object_name = "articles"
    paginate_by = 6

    def get_queryset(self):
        return Article.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(get_site_context())
        return context


class ArticleDetailView(DetailView):
    model = Article
    template_name = "article_detail.html"
    context_object_name = "article"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile"] = Profile.objects.first()
        context["content_html"] = md_lib.markdown(
            self.object.content,
            extensions=["fenced_code", "tables", "codehilite"],
        )
        return context


class ManageView(View):
    template_name = "manage.html"

    def get(self, request):
        profile = Profile.objects.first() or Profile.objects.create(
            name="你的姓名",
            title="计算机专业学生",
            bio_short="在这里填写一句话介绍。",
        )
        context = get_site_context()
        skill_items = Skill.objects.select_related("category").all()
        context.update(
            {
                "profile_form": ProfileForm(instance=profile),
                "empty_forms": {
                    key: config["form"]()
                    for key, config in MODEL_CONFIG.items()
                    if key != "skill-category"
                },
                "skill_category_form": SkillCategoryForm(),
                "skill_items": skill_items,
                "edit_forms": {
                    key: [
                        {
                            "item": item,
                            "form": config["form"](instance=item),
                        }
                        for item in config["model"].objects.all()
                    ]
                    for key, config in MODEL_CONFIG.items()
                },
                "model_config": MODEL_CONFIG,
            }
        )
        return render(request, self.template_name, context)

    def post(self, request):
        profile = Profile.objects.first() or Profile.objects.create(
            name="你的姓名",
            title="计算机专业学生",
            bio_short="在这里填写一句话介绍。",
        )
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "个人简介已保存。")
        else:
            messages.error(request, "个人简介保存失败，请检查表单内容。")
        return redirect("manage")


class ItemCreateView(View):
    def post(self, request, model_name):
        config = MODEL_CONFIG.get(model_name)
        if not config:
            raise Http404("Unknown model")
        form = config["form"](request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, f"{config['label']}已新增。")
        else:
            messages.error(request, f"{config['label']}新增失败，请检查表单。")
        return redirect(f"{reverse('manage')}#{config['anchor']}")


class ItemUpdateView(View):
    def post(self, request, model_name, pk):
        config = MODEL_CONFIG.get(model_name)
        if not config:
            raise Http404("Unknown model")
        item = get_object_or_404(config["model"], pk=pk)
        form = config["form"](request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, f"{config['label']}已保存。")
        else:
            messages.error(request, f"{config['label']}保存失败，请检查表单。")
        return redirect(f"{reverse('manage')}#{config['anchor']}")


class ItemDeleteView(View):
    def post(self, request, model_name, pk):
        config = MODEL_CONFIG.get(model_name)
        if not config:
            raise Http404("Unknown model")
        get_object_or_404(config["model"], pk=pk).delete()
        messages.success(request, f"{config['label']}已删除。")
        return redirect(f"{reverse('manage')}#{config['anchor']}")


class ResumeExportView(View):
    def get(self, request):
        context = get_site_context()
        context["articles"] = Article.objects.all()[:5]
        return render(request, "resume_export.html", context)


@method_decorator(csrf_exempt, name="dispatch")
class ContactView(View):
    def post(self, request):
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if not name or not email or not message:
            return HttpResponse('<p class="text-danger">请填写所有字段。</p>')
        ContactMessage.objects.create(name=name, email=email, message=message)
        return HttpResponse('<p class="text-success">留言已发送，感谢！</p>')


@method_decorator(csrf_exempt, name="dispatch")
class HtmxEditProfile(View):
    def post(self, request):
        profile = Profile.objects.first()
        if not profile:
            return HttpResponse("No profile", status=404)
        field = request.POST.get("field")
        value = request.POST.get("value", "")
        allowed = ["name", "title", "bio_short", "bio_full", "github", "email"]
        if field not in allowed:
            return HttpResponse("Invalid field", status=400)
        setattr(profile, field, value)
        profile.save()
        return HttpResponse(value)


@method_decorator(csrf_exempt, name="dispatch")
class HtmxEditItem(View):
    model_map = {
        "education": Education,
        "competition": Competition,
        "certificate": Certificate,
        "project": Project,
        "grade": Grade,
        "skill": Skill,
    }

    allowed_fields = {
        "education": ["school", "major", "degree", "gpa", "description"],
        "competition": ["name", "award", "description"],
        "certificate": ["name", "issuer"],
        "project": ["name", "tech_stack", "description"],
        "grade": ["course_name", "score", "credit", "semester"],
        "skill": ["name", "proficiency"],
    }

    def post(self, request):
        model_name = request.POST.get("model")
        pk = request.POST.get("pk")
        field = request.POST.get("field")
        value = request.POST.get("value", "")
        model = self.model_map.get(model_name)
        if not model:
            return HttpResponse("Invalid model", status=400)
        if field not in self.allowed_fields.get(model_name, []):
            return HttpResponse("Invalid field", status=400)
        item = get_object_or_404(model, pk=pk)
        setattr(item, field, value)
        item.save()
        return HttpResponse(str(value))
