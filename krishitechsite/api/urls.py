from django.urls import path, re_path
from django.views.static import serve
from django.conf import settings
from . import views
import os

urlpatterns = [
    # Static fallbacks for relative links
    re_path(r'^(?P<path>(css|js|images|data)/.*)$', serve, {'document_root': os.path.join(settings.BASE_DIR, 'static')}),

    # API Routes
    path('api/crops', views.get_crops, name='api_crops'),
    path('api/auth/register', views.auth_register, name='api_auth_register'),
    path('api/auth/login', views.auth_login, name='api_auth_login'),
    path('api/auth/logout', views.auth_logout, name='api_auth_logout'),
    path('api/market', views.live_market_prices, name='api_live_market'),
    path('api/sell', views.sell_crop, name='api_sell_crop'),
    path('api/cancel', views.cancel_registration, name='api_cancel'),
    
    # Frontend Routes
    path('', views.index_view, name='index'),
    path('<str:page>.html', views.page_view, name='page_view'),
]
