from django.shortcuts import render, redirect, HttpResponse
from utils.bootstrap import BootStrapModelForm, BootStrapForm
from . import models
from django import forms
from django.core.exceptions import ValidationError
from utils.encrypt import md5
from utils.code import check_code
from io import BytesIO
from roombattle_module.views import CreateRoomModelForm
# Create your views here.


# 首页
def index(request):
    form = CreateRoomModelForm()
    return render(request, 'index.html', {'form': form})


# 注册表单
class UserModelForm(BootStrapModelForm):
    confirm_password = forms.CharField(
        label="确认密码",
        widget=forms.PasswordInput(render_value=True)
    )

    class Meta:
        model = models.User
        fields = ["username", "password"]
        widgets = {
            "password": forms.PasswordInput(render_value=True)
        }

    def clean_password(self):
        # 密码加密钩子
        pwd = self.cleaned_data.get("password")
        return md5(pwd)

    def clean_confirm_password(self):
        # 密码确认钩子
        pwd = self.cleaned_data.get("password")
        confirm_pwd = md5(self.cleaned_data.get("confirm_password"))
        if pwd != confirm_pwd:
            raise ValidationError("两次输入密码不一致")
        return confirm_pwd


# 注册请求
def register(request):
    if request.method == "GET":
        form = UserModelForm()
        return render(request, 'user_module/register.html', {'form': form})

    form = UserModelForm(data=request.POST)
    if form.is_valid():
        form.save()
        return render(request, 'middle.html')
    return render(request, 'user_module/register.html', {'form': form})


# 登录表单
class LoginForm(BootStrapForm):
    username = forms.CharField(
        label="用户名",
        widget=forms.TextInput,
        required=True
    )
    password = forms.CharField(
        label="密码",
        widget=forms.PasswordInput(render_value=True),
        required=True
    )
    image_code = forms.CharField(
        label="图片验证码",
        widget=forms.TextInput,
        required=True
    )

    def clean_password(self):
        return md5(self.cleaned_data.get("password"))


# 登录请求
def login(request):
    if request.method == "GET":
        form = LoginForm()
        return render(request, 'user_module/login.html', {'form': form})

    form = LoginForm(data=request.POST)
    if form.is_valid():
        # 图片验证
        user_input_code = form.cleaned_data.pop('image_code')
        code = request.session.get('image_code', "")
        if code.upper() != user_input_code.upper():
            form.add_error("image_code", "验证码输入错误")
            return render(request, 'user_module/login.html', {'form': form})
        # 找到目标账户
        user_object = models.User.objects.filter(**form.cleaned_data).first()
        if not user_object:
            form.add_error("password", "用户名或密码错误，请重新输入（注意大小写）")
            return render(request, 'user_module/login.html', {'form': form})
        # 通过验证后
        request.session["info"] = {
            'id': user_object.id,
            'account': user_object.username,
            'is_login': True
        }
        request.session.set_expiry(36000)
        return redirect('/index/')
    # 输入字符不合法
    return render(request, 'user_module/login.html', {'form': form})


# 注销请求
def logout(request):
    request.session.clear()
    return redirect('/login/')


# 生成图片验证码
def image_code(request):
    img, code_string = check_code()
    # 将图片数值写入session 120s失效
    request.session['image_code'] = code_string
    request.session.set_expiry(120)

    stream = BytesIO()
    img.save(stream, 'png')
    return HttpResponse(stream.getvalue())

