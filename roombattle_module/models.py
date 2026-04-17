from django.db import models

# Create your models here.


class RoomInfo(models.Model):
    account = models.CharField(verbose_name="房主账户", max_length=32)
    player1_account = models.CharField(verbose_name="玩家1账户", max_length=32)
    player2_account = models.CharField(verbose_name="玩家2账户", max_length=32)
    mode_choices = (
        (1, "单人模式"),
        (2, "人机模式"),
        (3, "bot对战模式"),
        (4, "双人模式"),
    )
    mode = models.SmallIntegerField(verbose_name="游戏模式", choices=mode_choices)
    boardInfo = models.CharField(verbose_name="棋局信息", max_length=128)
    tempLog = models.TextField(verbose_name="暂存的对局信息", null=True)
