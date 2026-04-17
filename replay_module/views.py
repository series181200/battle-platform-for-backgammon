import json
from django.shortcuts import render, HttpResponse
from . import models
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
from roombattle_module import models as rm
from utils.pagination import Pagination


# Create your views here.


# 保存对局记录
@csrf_exempt
def save_replay(request):
    log = request.POST.get('boardLog')
    player1 = request.POST.get('player1')
    player2 = request.POST.get('player2')
    user_id = request.session.get('info', {}).get('id')
    if player2:
        models.Replay.objects.create(account_id=user_id, log=log, player1=player1, player2=player2)
    else:
        models.Replay.objects.create(account_id=user_id, log=log, player1=player1)
    return HttpResponse(json.dumps({"status": True}))


@csrf_exempt
def save_replay_battle(request):
    log = request.POST.get('boardLog')
    room_id = request.POST.get('room_id')
    user_id = request.session.get('info', {}).get('id')
    room = rm.RoomInfo.objects.filter(id=room_id).first()
    player1 = room.player1_account
    player2 = room.player2_account
    models.Replay.objects.create(account_id=user_id, log=log, player1=player1, player2=player2)
    return HttpResponse(json.dumps({"status": True}))


# 展示对局记录
def replay_list(request):
    user = request.session.get('info', {}).get('account')
    user_id = request.session.get('info', {}).get('id')
    queryset = models.Replay.objects.filter(Q(player1=user) | Q(player2=user) | Q(account_id=user_id)).all()
    page_object = Pagination(request, queryset)
    page_string = page_object.html()
    page_queryset = page_object.page_queryset
    return render(
        request,
        'replay_module/replay_list.html',
        {
            'queryset': page_queryset,
            "page_string": page_string,
        }
    )


# 观看对局记录
def open_replay(request, replay_id):
    log = models.Replay.objects.filter(id=replay_id).first().log
    return render(request, 'replay_module/replay.html', {'log': log})
