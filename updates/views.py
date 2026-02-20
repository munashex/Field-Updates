from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.template.loader import render_to_string

from .models import FieldUpdate
from .forms import FieldUpdateForm

class HomeView(ListView):
    model = FieldUpdate
    template_name = 'home.html'
    context_object_name = 'updates'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(message__icontains=query)
            )
        return queryset

class ProfileView(DetailView):
    model = User
    template_name = 'profile.html'
    context_object_name = 'profile_user'
    slug_field = 'username'
    slug_url_kwarg = 'username'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_updates = self.object.updates.all()
        paginator = Paginator(user_updates, 10)
        page_number = self.request.GET.get('page')
        context['updates'] = paginator.get_page(page_number)
        context['total_posts'] = user_updates.count()
        return context

class UpdateCreateView(LoginRequiredMixin, CreateView):
    model = FieldUpdate
    form_class = FieldUpdateForm
    template_name = 'update_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class UpdateUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = FieldUpdate
    form_class = FieldUpdateForm
    template_name = 'update_form.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        update = self.get_object()
        return self.request.user == update.author

class UpdateDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = FieldUpdate
    template_name = 'update_confirm_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        update = self.get_object()
        return self.request.user == update.author

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.delete()
        if request.htmx:
            return HttpResponse(status=200, headers={'HX-Trigger': 'updateListChanged'})
        return redirect(self.success_url)
