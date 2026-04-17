"""
URL configuration for 毕业设计 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_module import views as umv
from roombattle_module import views as rmv
from bot_module import views as bmv
from replay_module import views as pmv

urlpatterns = [
    path('admin/', admin.site.urls),

    path('index/', umv.index),
    path('register/', umv.register),
    path('login/', umv.login),
    path('logout/', umv.logout),
    path('image/code/', umv.image_code),

    path('create/room/', rmv.create_room),
    path('join/hall/', rmv.join_hall),
    path('join/<int:nid>/room/', rmv.join_room),
    path('single-mode/<int:room_id>/', rmv.single_mode),
    path('battle-mode/<int:room_id>/', rmv.battle_mode),
    path('manvsbot-mode/<int:room_id>/',rmv.manvsbot_mode),
    path('botvsbot-mode/<int:room_id>/',rmv.botvsbot_mode),
    path('delete/room/',rmv.delete_room),
    path('gameover/<int:room_id>/', rmv.game_over),
    path('save/room/',rmv.save_room),
    path('continue/<int:room_id>/game/',rmv.continue_game),
    path('test/', rmv.test),

    path('bot/manage/',bmv.bot_manage),
    path('bot/create/',bmv.bot_create),
    path('edit/<int:bot_id>/bot/', bmv.bot_edit),
    path('delete/<int:bot_id>/bot/', bmv.bot_delete),
    path('updateScore/',bmv.update_score),
    path('ranking/list/',bmv.ranking_list),

    path('save/replay/',pmv.save_replay),
    path('replay/list/',pmv.replay_list),
    path('open/replay/<int:replay_id>/',pmv.open_replay),
    path('save/replay-battle/',pmv.save_replay_battle)

]
