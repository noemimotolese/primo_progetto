from django.urls import path
from .views import todos_view, index, test_spotify, spotify_login, spotify_callback, spotify_success

app_name="api"

urlpatterns = [
    path('', index, name='index'),
    path('todos/', todos_view, name='todos'),
    path('spotify-login/', spotify_login, name='spotify_login'),
    path('spotify-callback/', spotify_callback, name='spotify_callback'),
    path('spotify-success/', spotify_success, name='spotify_success'),
    path('test-spotify/', test_spotify, name='test_spotify'), # La tua view esistente
]