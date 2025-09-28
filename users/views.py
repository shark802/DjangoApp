from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import User
from .forms import UserForm

def user_list(request):
    """
    Display a list of all users with search and pagination.
    This is the Controller part of MVC - it handles the business logic.
    """
    # Get search query
    search_query = request.GET.get('search', '')
    
    # Get all users
    users = User.objects.all()
    
    # Apply search filter if query exists
    if search_query:
        users = users.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(users, 10)  # Show 10 users per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_users': users.count(),
    }
    
    return render(request, 'users/user_list.html', context)

def user_detail(request, user_id):
    """
    Display detailed information about a specific user.
    """
    user = get_object_or_404(User, id=user_id)
    context = {'user': user}
    return render(request, 'users/user_detail.html', context)

def user_create(request):
    """
    Handle user creation (CREATE operation in CRUD).
    """
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User "{user.full_name}" has been created successfully!')
            return redirect('user_detail', user_id=user.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserForm()
    
    context = {
        'form': form,
        'title': 'Create New User',
        'submit_text': 'Create User'
    }
    return render(request, 'users/user_form.html', context)

def user_update(request, user_id):
    """
    Handle user update (UPDATE operation in CRUD).
    """
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User "{user.full_name}" has been updated successfully!')
            return redirect('user_detail', user_id=user.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserForm(instance=user)
    
    context = {
        'form': form,
        'user': user,
        'title': f'Update {user.full_name}',
        'submit_text': 'Update User'
    }
    return render(request, 'users/user_form.html', context)

def user_delete(request, user_id):
    """
    Handle user deletion (DELETE operation in CRUD).
    """
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        user_name = user.full_name
        user.delete()
        messages.success(request, f'User "{user_name}" has been deleted successfully!')
        return redirect('user_list')
    
    context = {'user': user}
    return render(request, 'users/user_confirm_delete.html', context)

def user_delete_ajax(request, user_id):
    """
    Handle user deletion via AJAX (for better UX).
    """
    if request.method == 'POST':
        try:
            user = get_object_or_404(User, id=user_id)
            user_name = user.full_name
            user.delete()
            return JsonResponse({
                'success': True,
                'message': f'User "{user_name}" has been deleted successfully!'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': f'Error deleting user: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'message': 'Invalid request method'})

def dashboard(request):
    """
    Display dashboard with user statistics.
    """
    total_users = User.objects.count()
    active_users = User.objects.filter(status='active').count()
    inactive_users = User.objects.filter(status='inactive').count()
    suspended_users = User.objects.filter(status='suspended').count()
    
    # Recent users (last 5)
    recent_users = User.objects.order_by('-created_at')[:5]
    
    context = {
        'total_users': total_users,
        'active_users': active_users,
        'inactive_users': inactive_users,
        'suspended_users': suspended_users,
        'recent_users': recent_users,
    }
    
    return render(request, 'users/dashboard.html', context)