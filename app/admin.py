from django.contrib import admin
from .models import chat, Mensagem
from .models import chat_usuario

# Register your models here.
@admin.register(chat)
class chatAdmin(admin.ModelAdmin):
     list_display = ('nome', 'descricao', 'data_de_criacao')

@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ('conteudo', 'emissor_id', 'chat_id', 'data_envio', 'data_visualizada')

@admin.register(chat_usuario)
class chat_usuarioAdmin(admin.ModelAdmin):
    list_display = ('chat_id', 'usuario_id')                                                                                   