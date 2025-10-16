from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.template.loader import render_to_string
from .models import Task
from .forms import TaskForm


def save_user_form(request, form, templates):
	data = {}
	if request.method == 'POST':
		if form.is_valid():
			form.save()
			data['form_is_valid'] = True  # used by JS
			task = Task.objects.all()
			data['html_user_list'] = render_to_string('task/includes/partial_user_list.html', {'task': task})
		else:
			data['form_is_valid'] = False
	context = {'form': form}
	data['html_form'] = render_to_string(templates, context, request=request)
	return JsonResponse(data)




def user_list(request):
	task = Task.objects.all()
	return render(request, 'task/user_list.html', {'task': task})




def user_create(request):
	if request.method == 'POST':
		form = TaskForm(request.POST)
	else:
		form = TaskForm()
	return save_user_form(request, form, '/')




def user_update(request, pk):
	task = get_object_or_404(Task, pk=pk)
	if request.method == 'POST':
		form = TaskForm(request.POST, instance=task)
	else:
		form = TaskForm(instance=task)
	return save_user_form(request, form, 'task/includes/partial_user_update.html')




def user_delete(request, pk):
	task = get_object_or_404(Task, pk=pk)
	data = {}
	if request.method == 'POST':
		task.delete()
		data['form_is_valid'] = True
		task = Task.objects.all()
		data['html_user_list'] = render_to_string('task/includes/partial_user_list.html', {'task': task})
	else:
		context = {'task': task}
		data['html_form'] = render_to_string('task/includes/partial_user_delete.html', context, request=request)
	return JsonResponse(data)