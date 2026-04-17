from django.shortcuts import render, redirect, HttpResponse
from . import models
from django.views.decorators.csrf import csrf_exempt
import json


# 返回bot管理页面及列表
def bot_manage(request):
    user_id = request.session.get('info', {}).get('id')
    queryset = models.Bot.objects.filter(account_id=user_id).all().order_by('id')
    return render(request, "bot_module/bot_manage.html", {"queryset": queryset})


# 新建bot界面
def bot_create(request):
    if request.method == "GET":
        return render(request, "bot_module/bot_create.html")
    bot_name = request.POST.get("bot_name")
    is_open = request.POST.get('open')
    user_id = request.session.get('info', {}).get('id')
    code = request.POST.get("code")
    models.Bot.objects.create(botName=bot_name, code=code, account_id=user_id, open=is_open)
    return redirect("/bot/manage/")


# 编辑bot请求
def bot_edit(request, bot_id):
    if request.method == "GET":
        obj = models.Bot.objects.filter(id=bot_id).first()
        return render(request, "bot_module/bot_edit.html", {"obj": obj})
    bot_name = request.POST.get("bot_name")
    code = request.POST.get("code")
    models.Bot.objects.filter(id=bot_id).update(botName=bot_name, code=code)
    return redirect("/bot/manage/")


# 删除bot请求
def bot_delete(request, bot_id):
    obj = models.Bot.objects.filter(id=bot_id).first()
    obj.delete()
    return redirect("/bot/manage/")


# 更新bot成绩
@csrf_exempt
def update_score(request):
    winner = request.POST.get('winner')
    loser = request.POST.get("loser")
    score = int(request.POST.get("score"))
    print(score, winner, loser)
    if winner and loser:
        win_bot = models.Bot.objects.filter(id=winner).first()
        loss_bot = models.Bot.objects.filter(id=loser).first()
        if win_bot.open == 1 and loss_bot.open == 1:
            win_bot.score += score
            win_bot.save()
            loss_bot.score -= score
            loss_bot.save()
    return HttpResponse(json.dumps({"status": True}))


def ranking_list(request):
    queryset = models.Bot.objects.filter(open=1).all().order_by('-score')
    return render(
        request,
        'bot_module/ranking_list.html',
        {
            'queryset': queryset
        }
    )
