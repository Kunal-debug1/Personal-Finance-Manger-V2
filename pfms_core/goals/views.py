from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import GoalForm,Goal


@login_required
def goal_list(request):
    goals = Goal.objects.filter(user=request.user)
    return render(request, 'goals/list.html', {'goals': goals})


@login_required
def goal_add(request):
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user  # link goal to logged-in user
            goal.save()
            return redirect('goals:list')  # after adding, go to goals list
    else:
        form = GoalForm()
    return render(request, 'goals/add.html', {'form': form})
