# ============================================================
# 模块：表单样式混入类（Mixin）
# 作用：统一给表单字段加 Bootstrap 的 form-control 样式和 placeholder
# 说明：文件上传类字段不能套 form-control，用 bootstrap_exclude_fields 排除
# ============================================================
from django import forms


class BootStrap:
    """表单样式混入类：子类声明 bootstrap_exclude_fields 可跳过指定字段"""

    bootstrap_exclude_fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            # 排除字段：不套 form-control 样式（例如文件上传框）
            if name in self.bootstrap_exclude_fields:
                continue
            # 字段中有属性，保留原来的属性，没有属性，才增加
            if field.widget.attrs:
                field.widget.attrs["class"] = "form-control"
                field.widget.attrs["placeholder"] = field.label
            else:
                field.widget.attrs = {
                    "class": "form-control",
                    "placeholder": field.label,
                }


class BootStrapForm(BootStrap, forms.Form):
    """普通 Form 的样式基类"""


class BootStrapModelForm(BootStrap, forms.ModelForm):
    """ModelForm 的样式基类"""
