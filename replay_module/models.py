from django.db import models
from user_module.models import User
# Create your models here.


class Replay(models.Model):
    account = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="所属账户")
    player1 = models.CharField(verbose_name="玩家1", max_length=64)
    player2 = models.CharField(verbose_name="玩家2", max_length=64, null=True)
    log = models.TextField(verbose_name="对局信息", null=True)
    c_time = models.DateTimeField(auto_now_add=True)
