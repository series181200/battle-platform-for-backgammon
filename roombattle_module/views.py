from django.shortcuts import render, redirect
from utils.bootstrap import BootStrapModelForm
from . import models
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from bot_module import models as bm
from django.db.models import Q
from utils.pagination import Pagination
# Create your views here.


# 创建房间表单
class CreateRoomModelForm(BootStrapModelForm):
    class Meta:
        model = models.RoomInfo
        fields = ["mode"]


# 创建房间请求
@csrf_exempt
def create_room(request):
    form = CreateRoomModelForm(data=request.POST)
    if form.is_valid():
        now_user = request.session.get('info', {}).get('account')
        # 一个用户同时只能在一个房间里
        row_obj = models.RoomInfo.objects.filter(account=now_user).first()
        if row_obj:
            row_obj.delete()

        form.instance.account = now_user
        form.instance.boardInfo = "0 4 0 0 0 0 9 0 5 0 0 0 10 9 0 0 0 6 0 10 0 0 0 0 3 0 0"
        form.save()
        room_id = form.instance.id
        return JsonResponse({"status": True, "room": room_id})
    return JsonResponse({"status": False, "error": form.errors})


# 进入游戏大厅
def join_hall(request):
    data_dict = {}
    value = request.GET.get("q", '')
    if value:
        data_dict['id__contains'] = value

    queryset = models.RoomInfo.objects.filter(**data_dict).order_by('id')
    page_object = Pagination(request, queryset)
    page_string = page_object.html()
    page_queryset = page_object.page_queryset

    return render(
        request,
        'room-battle_module/hall.html',
        {
            "queryset": page_queryset,
            "search_data": value,
            "page_string": page_string,
        }
    )


# 加入nid房间
def join_room(request, nid):
    row_object = models.RoomInfo.objects.filter(id=nid).first()
    now_user = request.session.get('info', {}).get('account')
    # 一个用户同时只能在一个房间里

    old_obj = models.RoomInfo.objects.filter(account=now_user).first()
    if old_obj:
        old_obj.delete()

    if not row_object.player1_account:
        user = request.session.get('info', {}).get('id')
        row_object.player1_account = request.session.get('info', {}).get('account')
        row_object.save()
        if row_object.mode == 2 or row_object.mode == 3:
            queryset = bm.Bot.objects.filter(Q(account_id=user) | Q(open=1)).all().order_by('id')
            return render(request, 'room-battle_module/room.html', {'obj': row_object, 'queryset': queryset})
        return render(request, 'room-battle_module/room.html', {'obj': row_object})
    if not row_object.player2_account:
        row_object.player2_account = request.session.get('info', {}).get('account')
        row_object.save()
        return render(request, 'room-battle_module/room.html', {'obj': row_object})

    return redirect('/join/hall/')


# 开启单人模式
def single_mode(request, room_id):
    user = request.session.get('info', {}).get('account')
    return render(request, 'room-battle_module/single-mode.html', {'player1': user, 'room_id': room_id})


# 开启双人模式
def battle_mode(request, room_id):
    obj = models.RoomInfo.objects.filter(id=room_id).first()
    if obj.account == request.session.get('info', {}).get('account'):
        player = 0
    else:
        player = 1
    return render(request, 'room-battle_module/battle-mode.html', {'obj': obj, 'player': player})


# 开启人机模式
def manvsbot_mode(request, room_id):
    bot_id = request.POST.get('bot_id')

    room = models.RoomInfo.objects.filter(id=room_id).first()
    room.player2_account = bot_id
    room.save()

    obj = bm.Bot.objects.filter(id=bot_id).first()
    user = request.session.get('info', {}).get('account')
    return render(
        request,
        'room-battle_module/manvsbot-mode.html',
        {
            "obj": obj,
            'player1': user,
            'room_id': room_id
        }
    )


# 开启bot对战模式
def botvsbot_mode(request, room_id):
    bot_id1 = request.POST.get('bot_id1')
    bot_id2 = request.POST.get('bot_id2')

    room = models.RoomInfo.objects.filter(id=room_id).first()
    room.player1_account = bot_id1
    room.player2_account = bot_id2
    room.save()

    obj1 = bm.Bot.objects.filter(id=bot_id1).first()
    obj2 = bm.Bot.objects.filter(id=bot_id2).first()
    return render(
        request,
        'room-battle_module/botvsbot-mode.html',
        {
            'obj1': obj1,
            'obj2': obj2,
            'room_id': room_id
        }
    )


# 关闭房间退出游戏
def game_over(request, room_id):
    obj = models.RoomInfo.objects.filter(id=room_id).first()
    obj.delete()
    return redirect('/index/')


# 暂存游戏数据
@csrf_exempt
def save_room(request):
    info = request.POST.get('info')
    room_id = request.POST.get('room_id')
    temp_log = request.POST.get('tempLog')
    player2 = request.POST.get('player2')
    room = models.RoomInfo.objects.filter(id=room_id).first()
    if player2:
        room.player2_account = player2
    room.boardInfo = info
    room.tempLog = temp_log
    room.save()
    return JsonResponse({"status": True})


# 继续对局
def continue_game(request, room_id):
    room = models.RoomInfo.objects.filter(id=room_id).first()
    info = room.boardInfo
    temp_log = room.tempLog
    if room.mode == 1:
        user = request.session.get('info', {}).get('account')
        return render(
            request,
            'room-battle_module/single-mode.html',
            {
                'player1': user,
                'room_id': room_id,
                'boardInfo': info,
                'pause': True,
                'tempLog': temp_log
             }
        )
    if room.mode == 2:
        bot_id = room.player2_account
        obj = bm.Bot.objects.filter(id=bot_id).first()
        user = request.session.get('info', {}).get('account')
        return render(
            request,
            'room-battle_module/manvsbot-mode.html',
            {
                "obj": obj,
                'player1': user,
                'room_id': room_id,
                'boardInfo': info,
                'pause': True,
                'tempLog': temp_log
            }
        )


# 删除房间
@csrf_exempt
def delete_room(request):
    room_id = request.POST.get('room_id')
    room = models.RoomInfo.objects.filter(id=room_id).first()
    room.delete()
    return JsonResponse({"status": True})


# 测试
@csrf_exempt
def test(request):
    print("text成功")
    return JsonResponse({"status": False})
