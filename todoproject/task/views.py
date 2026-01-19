from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from .models import Task
from .forms import TaskForm, SignUpForm
from django.views.generic.edit import FormView

class TaskListView(LoginRequiredMixin, ListView):
    model= Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)

        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        order = self.request.GET.get('order')
        if order:
            queryset = queryset.order_by(order)

        return queryset

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class= TaskForm
    template_name = 'tasks/task_form.html' 
    success_url = reverse_lazy('task-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html' 
    success_url = reverse_lazy('task-list')

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html' 
    success_url = reverse_lazy('task-list')

class SignUpView(FormView):
    template_name = 'registration/signup.html'
    form_class= SignUpForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    