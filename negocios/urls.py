from django.urls import path
from .views import EmpresaListView, EmpresaDetailView

urlpatterns = [
    path('', EmpresaListView.as_view(), name='empresa_list'),
    path('empresa/<slug:slug>/', EmpresaDetailView.as_view(), name='empresa_detail'),
]
