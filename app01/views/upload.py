# ============================================================
# 模块：文件上传（第20章）
# 作用：演示三种上传方式
#   1. 原始方式：request.FILES + chunks() 分块写盘
#   2. 普通 Form：自己决定文件存哪、数据库存什么路径（Boss.img 是 CharField）
#   3. ModelForm：FileField 自动保存到 MEDIA_ROOT/upload_to，数据库只存相对路径
# ============================================================
import os

from django.conf import settings
from django.shortcuts import render, HttpResponse
from django import forms

from app01 import models
from app01.utils.bootstrap import BootStrapForm, BootStrapModelForm


# ============================================================
# 原始方式上传
# URL: /upload/list/
# ============================================================
def upload_list(request):
    """ 原始方式：从 request.FILES 取文件，分块写入项目根目录 """
    if request.method == "GET":
        return render(request, 'upload_list.html')

    file_object = request.FILES.get("avatar")
    # 未选择文件直接提交时 file_object 为 None，这里做一次判空
    if not file_object:
        return HttpResponse("请选择要上传的文件")

    f = open(file_object.name, mode='wb')
    for chunk in file_object.chunks():
        f.write(chunk)
    f.close()

    return HttpResponse("上传成功：%s" % file_object.name)


# ============================================================
# 普通 Form 上传（配合 Boss 表）
# URL: /upload/form/
# ============================================================
class UpForm(BootStrapForm):
    bootstrap_exclude_fields = ['img']   # 文件框不套 form-control

    name = forms.CharField(label="姓名")
    age = forms.IntegerField(label="年龄")
    img = forms.FileField(label="头像")


def upload_form(request):
    """ 普通 Form + 手动写文件，数据库保存相对路径 """
    title = "Form上传"
    if request.method == "GET":
        form = UpForm()
        return render(request, 'upload_form.html', {"form": form, "title": title})

    form = UpForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        image_object = form.cleaned_data.get("img")

        # 文件写到 media/boss/，与数据库中保存的相对路径保持一致
        boss_dir = os.path.join(settings.MEDIA_ROOT, "boss")
        if not os.path.exists(boss_dir):
            os.makedirs(boss_dir)

        media_path = os.path.join(boss_dir, image_object.name)
        with open(media_path, mode='wb') as f:
            for chunk in image_object.chunks():
                f.write(chunk)

        models.Boss.objects.create(
            name=form.cleaned_data['name'],
            age=form.cleaned_data['age'],
            img="boss/" + image_object.name,
        )
        return HttpResponse("上传成功")
    return render(request, 'upload_form.html', {"form": form, "title": title})


# ============================================================
# ModelForm 上传（City 表，自动保存文件）
# URL: /upload/modal/form/
# ============================================================
class UpModelForm(BootStrapModelForm):
    bootstrap_exclude_fields = ['img']

    class Meta:
        model = models.City
        fields = "__all__"


def upload_modal_form(request):
    """ 上传文件和数据（modelForm）"""
    title = "ModelForm上传文件"
    if request.method == "GET":
        form = UpModelForm()
        return render(request, 'upload_form.html', {"form": form, 'title': title})

    form = UpModelForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        form.save()  # 文件自动保存到 upload_to 目录，路径写入数据库
        return HttpResponse("成功")
    return render(request, 'upload_form.html', {"form": form, 'title': title})


# ============================================================
# 头像预览（tt.html）
# URL: /tt/
# ============================================================
class XXModelForm(BootStrapModelForm):
    class Meta:
        model = models.XX
        fields = "__all__"


def tt(request):
    """ 新建头像：前端用 FileReader 本地预览，提交后 ModelForm 自动保存文件 """
    if request.method == "GET":
        form = XXModelForm()
        return render(request, 'tt.html', {"form": form})

    form = XXModelForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        form.save()
    return render(request, 'tt.html', {"form": form})
