from django.http import HttpResponse


def home(request):
    return HttpResponse(
        "<h1>dockngo fonctionne</h1>"
        "<p>Site Django déployé avec Docker et Ansible.</p>"
    )