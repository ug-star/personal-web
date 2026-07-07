from django.db import models


class Profile(models.Model):
    name = models.CharField("姓名", max_length=50)
    title = models.CharField("头衔", max_length=200, help_text="例如：计算机科学与技术 大三学生")
    bio_short = models.TextField("一句话介绍", max_length=300)
    bio_full = models.TextField("详细介绍", blank=True)
    avatar = models.ImageField("头像", upload_to="avatars/", blank=True)
    github = models.URLField("GitHub", blank=True)
    email = models.EmailField("邮箱", blank=True)

    class Meta:
        verbose_name = "个人简介"
        verbose_name_plural = "个人简介"

    def __str__(self):
        return self.name


class Education(models.Model):
    school = models.CharField("学校", max_length=100)
    major = models.CharField("专业", max_length=100)
    degree = models.CharField("学位", max_length=50, help_text="例如：本科 / 硕士")
    start_year = models.IntegerField("入学年份")
    end_year = models.IntegerField("毕业年份", blank=True, null=True, help_text="在读可不填")
    gpa = models.CharField("GPA", max_length=10, blank=True, help_text="例如：3.8/4.0")
    description = models.TextField("补充说明", blank=True)
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "教育背景"
        verbose_name_plural = "教育背景"
        ordering = ["order", "-start_year"]

    def __str__(self):
        return f"{self.school} - {self.major}"


class Competition(models.Model):
    class Level(models.TextChoices):
        SCHOOL = "school", "校级"
        PROVINCE = "province", "省级"
        NATIONAL = "national", "国家级"
        INTERNATIONAL = "international", "国际级"

    name = models.CharField("比赛名称", max_length=200)
    level = models.CharField("级别", max_length=20, choices=Level.choices, default=Level.SCHOOL)
    award = models.CharField("获奖", max_length=100, help_text="例如：一等奖 / 金奖")
    date = models.DateField("时间")
    description = models.TextField("描述", blank=True)
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "竞赛经历"
        verbose_name_plural = "竞赛经历"
        ordering = ["order", "-date"]

    def __str__(self):
        return self.name


class Certificate(models.Model):
    name = models.CharField("证书名称", max_length=200)
    issuer = models.CharField("颁发机构", max_length=200, blank=True)
    date = models.DateField("获取时间")
    image = models.ImageField("证书图片", upload_to="certificates/", blank=True)
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "证书资质"
        verbose_name_plural = "证书资质"
        ordering = ["order", "-date"]

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField("项目名称", max_length=200)
    tech_stack = models.CharField("技术栈", max_length=300, help_text="例如：Python / Django / PostgreSQL")
    description = models.TextField("项目描述")
    github_url = models.URLField("GitHub 地址", blank=True)
    demo_url = models.URLField("演示地址", blank=True)
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "项目作品"
        verbose_name_plural = "项目作品"
        ordering = ["order", "-id"]

    def __str__(self):
        return self.name


class Grade(models.Model):
    course_name = models.CharField("课程名称", max_length=200)
    score = models.CharField("成绩", max_length=20, help_text="例如：92 / A")
    credit = models.DecimalField("学分", max_digits=4, decimal_places=1, default=0)
    semester = models.CharField("学期", max_length=50, help_text="例如：2024-2025 第一学期")
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "成绩单"
        verbose_name_plural = "成绩单"
        ordering = ["order", "semester"]

    def __str__(self):
        return f"{self.course_name} - {self.score}"


class Article(models.Model):
    title = models.CharField("标题", max_length=200)
    content = models.TextField("正文", help_text="支持 Markdown 格式")
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "个人随笔"
        verbose_name_plural = "个人随笔"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class SkillCategory(models.Model):
    name = models.CharField("分类名称", max_length=50, help_text="例如：编程语言 / 框架 / 工具")
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "技能分类"
        verbose_name_plural = "技能分类"
        ordering = ["order"]

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, verbose_name="分类")
    name = models.CharField("技能名称", max_length=100)
    proficiency = models.IntegerField("熟练度", default=80, help_text="0-100")
    order = models.IntegerField("排序", default=0)

    class Meta:
        verbose_name = "技能"
        verbose_name_plural = "技能"
        ordering = ["category__order", "order"]

    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"


class ContactMessage(models.Model):
    name = models.CharField("姓名", max_length=50)
    email = models.EmailField("邮箱")
    message = models.TextField("留言内容")
    created_at = models.DateTimeField("发送时间", auto_now_add=True)
    is_read = models.BooleanField("已读", default=False)

    class Meta:
        verbose_name = "留言"
        verbose_name_plural = "留言"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.created_at:%Y-%m-%d}"
