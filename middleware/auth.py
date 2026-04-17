from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect
import re

# 定义权限认证中间件
class AuthMiddleware(MiddlewareMixin):

    def process_request(self, request):
        # 排除不需要登录验证的url

        if request.path_info in {
            "/login/",
            "/register/",
            "/image/code/",
            "/test_ws/",
            '/admin/',
            '/admin/login/',
            '/admin/bot_module/bot/',
        }:
            return
        # 读取当前数据库session信息
        admin_id = request.session.get("_auth_user_id")
        info_dict = request.session.get("info")
        if info_dict or admin_id:
            return
        return redirect('/login/')
