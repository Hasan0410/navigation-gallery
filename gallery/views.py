from django.shortcuts import render, redirect
from .models import Image
from .forms import ImageUploadForm

from django.contrib.auth.decorators import user_passes_test

@user_passes_test(lambda u: u.is_staff)
def upload(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.instance.category = "General"
            form.save()
            return redirect('index')
    else:
        form = ImageUploadForm()
    return render(request, 'gallery/upload.html', {'form': form})

def artist(request):
    return render(request, 'gallery/artist.html')

def exhibitions(request):
    return render(request, 'gallery/exhibitions.html')

def contact(request):
    return render(request, 'gallery/contact.html')

def index(request):
    query = request.GET.get('q')
    
    images = Image.objects.all().order_by('-created_at')
    
    if query:
        images = images.filter(title__icontains=query)
        
    return render(request, 'gallery/index.html', {
        'images': images,
    })
