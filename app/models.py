from django.db import models

# Create your models here.
class chat(models.Model):
    nome = models.TextField()
    descricao = models.TextField()
    data_de_criacao = models.DateTimeField(auto_now_add=True)

class Mensagem (models.Model):
    conteudo = models.TextField()
    emissor_id = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='mensagens_enviadas')
    chat_id = models.ForeignKey(chat, on_delete=models.CASCADE, related_name='mensagens')
    data_envio = models.DateTimeField(auto_now_add=True)
    data_visualizada = models.DateTimeField(null=True, blank=True)

class chat_usuario(models.Model):
    chat_id = models.ForeignKey(chat, on_delete=models.CASCADE, related_name='usuarios')
    usuario_id = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='chats')
