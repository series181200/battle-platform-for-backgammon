from channels.generic.websocket import WebsocketConsumer
from channels.exceptions import StopConsumer
from asgiref.sync import async_to_sync
member = []


class ChatConsumer(WebsocketConsumer):
    # 建立链接时触发
    def websocket_connect(self, message):
        group = self.scope['url_route']['kwargs'].get("group")
        member.append(group)
        async_to_sync(self.channel_layer.group_add)(group, self.channel_name)
        self.accept()
        data = {'type': 'websocket.receive', 'text': '#链接成功，请勿在聊天框发送以*，#,-,+开头的信息]链接用户:'}
        async_to_sync(self.channel_layer.group_send)(group, {"type": "chat.pipes", 'message': data})

    # 收到请求时触发
    def websocket_receive(self, message):
        group = self.scope['url_route']['kwargs'].get("group")
        if member.count(group) == 1:
            data = {'type': 'websocket.receive', 'text': '[您的对手不在房间内，请等待对手链接或结束游戏]'}
            async_to_sync(self.channel_layer.group_send)(group, {"type": "chat.pipes", 'message': data})
        else:
            async_to_sync(self.channel_layer.group_send)(group, {"type": "chat.pipes", 'message': message})

    def chat_pipes(self, event):
        text = event['message']['text']
        self.send(text)

    # 客户端主动断开链接时触发
    def websocket_disconnect(self, message):
        group = self.scope['url_route']['kwargs'].get("group")
        member.remove(group)
        async_to_sync(self.channel_layer.group_discard)(group, self.channel_name)
        raise StopConsumer()



