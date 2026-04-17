from django.db import models
from user_module.models import User

# Create your models here.


class Bot(models.Model):
    botName = models.CharField(verbose_name="bot名字", max_length=128)
    code = models.TextField(verbose_name="代码", null=True)
    # account_id 为表的一列，obj.account.username可以直接拿到该bot所属账户名字
    account = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="所属账户")
    score = models.IntegerField(verbose_name="得分", default=0)
    open = models.SmallIntegerField(verbose_name="是否公开", default=0)

    def __str__(self):
        return "bot名：" + self.botName + " 所属账号：" + self.account.username

    @property
    def username(self):
        return self.account.username
