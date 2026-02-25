from django.views.generic import ListView, DetailView
from .models import Empresa, Categoria

class EmpresaListView(ListView):
    model = Empresa
    template_name = 'negocios/empresa_list.html'
    context_object_name = 'empresas'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        nome = self.request.GET.get('nome')
        categoria = self.request.GET.get('categoria')
        if nome:
            queryset = queryset.filter(nome__icontains=nome)
        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        return context

class EmpresaDetailView(DetailView):
    model = Empresa
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    template_name = 'negocios/empresa_detail.html'
