from django.shortcuts import render
from .models import chat, Mensagem, chat_usuario

# Create your views here.
def index(request):
    chats = chat.objects.all() 
    print(chats)
    context = {'chats': chats}
    return render(request, 'index.html', context = context)

def conversa(request):
    return render(request, 'mensagem1.html')
