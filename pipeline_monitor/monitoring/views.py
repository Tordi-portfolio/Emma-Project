from django.shortcuts import render, redirect
from .models import PipelineData, Alert
from .forms import PipelineDataForm


# def dashboard(request):
#     data = PipelineData.objects.all().order_by('-timestamp')[:20]
#     alerts = Alert.objects.all().order_by('-created_at')[:10]

#     return render(request, 'dashboard.html', {
#         'data': data,
#         'alerts': alerts
#     })

def dashboard(request):
    data = PipelineData.objects.all().order_by('timestamp')  # ✅ FIX

    return render(request, 'dashboard.html', {
        'data': data,
        'alerts': Alert.objects.all().order_by('-created_at')[:10]
    })


def add_data(request):
    if request.method == 'POST':
        form = PipelineDataForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')  # ✅ redirect immediately
    else:
        form = PipelineDataForm()

    return render(request, 'add_data.html', {'form': form})


def clear_data(request):
    PipelineData.objects.all().delete()
    Alert.objects.all().delete()
    return redirect('dashboard')


def home(request):
    return render(request, 'home.html')