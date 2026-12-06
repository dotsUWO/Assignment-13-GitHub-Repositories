from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Prefetch
from .forms import RegisterForm, LoginForm, AddStudentForm
from .models import StudentRelationship, Assignment
from results.models import Result
from quizzes.models import Quiz

#helpers
def _group_results_by_subject(results):
    """Return grouped score data from a queryset of Result objects."""
    grouped = {}
    for result in results:
        subject  = result.quiz.subject or 'Other'
        quiz_name = result.quiz.name
        subj_data = grouped.setdefault(subject, {'quizzes': {}, '_scores': []})
        subj_data['quizzes'].setdefault(quiz_name, []).append(result)
        subj_data['_scores'].append(result.score)

    #computed stats / grouped resaults
    for data in grouped.values():
        scores = data.pop('_scores')
        data['stats'] = {
            'total':  len(scores),
            'avg':    round(sum(scores) / len(scores)) if scores else 0,
            'best':   int(max(scores)) if scores else 0,
            'lowest': int(min(scores)) if scores else 0,
        }
    return grouped


def _get_unlocked_avatars(user):
    """Return the set of avatar filenames the user has unlocked."""
    BASE = {'Ditto.png', 'Rattata.png', 'Ekans.png'}

    #unlock all avatars for teachers/parents
    if user.profile.is_teacher:
        return BASE | {
            '1-Geodude.png', '2-Graveler.png', '3-Golem.png',
            '1-Cleffa.png',  '2-Clefairy.png', '3-Clefable.png',
            '1-Squirtle.png',   '2-Wartortle.png',  '3-Blastoise.png',
            '1-Bulbasaur.png',  '2-Ivysaur.png',    '3-Venusaur.png',
            '1-Pichu.png',      '2-Pikachu.png',     '3-Raichu.png',
            '1-Charmander.png', '2-Charmeleon.png',  '3-Charizard.png',
        }

    #count perfect scores per subject/overall
    perfect = Result.objects.filter(user=user, score=100).select_related('quiz')
    counts = {'Math': 0, 'Science': 0, 'English': 0, 'Social Studies': 0}
    total = 0
    for r in perfect:
        total += 1
        if r.quiz.subject in counts:
            counts[r.quiz.subject] += 1

    #subject-specific evolutions
    chains = {
        'Math': ['1-Squirtle.png',   '2-Wartortle.png',  '3-Blastoise.png'],
        'Science': ['1-Bulbasaur.png',  '2-Ivysaur.png',    '3-Venusaur.png'],
        'English': ['1-Pichu.png',      '2-Pikachu.png',    '3-Raichu.png'],
        'Social Studies':['1-Charmander.png', '2-Charmeleon.png', '3-Charizard.png'],
    }
    #any subject evolutions
    any_chains = [
        ['1-Geodude.png', '2-Graveler.png', '3-Golem.png'],
        ['1-Cleffa.png',  '2-Clefairy.png', '3-Clefable.png'],
    ]

    unlocked = BASE.copy()
    for subject, stages in chains.items():
        for i, avatar in enumerate(stages, start=1):
            if counts[subject] >= i:
                unlocked.add(avatar)
    for chain in any_chains:
        for i, avatar in enumerate(chain, start=1):
            if total >= i:
                unlocked.add(avatar)
    return unlocked

#config for all avatar evolutions, their subject tie-ins, and unlock hints
AVATAR_GROUPS = [
    {
        'name': 'Freebies', 'subject': 'Default', 'hint': 'Always available',
        'stages': [
            {'file': 'Ditto.png',   'label': 'Ditto'},
            {'file': 'Rattata.png', 'label': 'Rattata'},
            {'file': 'Ekans.png',   'label': 'Ekans'},
        ],
    },
    {
        'name': "Rockin' It", 'subject': 'Any',
        'hint': 'Get 100% on any quizzes to unlock',
        'stages': [
            {'file': '1-Geodude.png',  'label': 'Geodude',  'req': '1 perfect score'},
            {'file': '2-Graveler.png', 'label': 'Graveler', 'req': '2 perfect scores'},
            {'file': '3-Golem.png',    'label': 'Golem',    'req': '3 perfect scores'},
        ],
    },
    {
        'name': "Lovin' It", 'subject': 'Any',
        'hint': 'Get 100% on any quizzes to unlock',
        'stages': [
            {'file': '1-Cleffa.png',   'label': 'Cleffa',   'req': '1 perfect score'},
            {'file': '2-Clefairy.png', 'label': 'Clefairy', 'req': '2 perfect scores'},
            {'file': '3-Clefable.png', 'label': 'Clefable', 'req': '3 perfect scores'},
        ],
    },
    {
        'name': 'Math Master', 'subject': 'Math',
        'hint': 'Get 100% on Math quizzes to unlock',
        'stages': [
            {'file': '1-Squirtle.png',  'label': 'Squirtle',  'req': '1 perfect Math score'},
            {'file': '2-Wartortle.png', 'label': 'Wartortle', 'req': '2 perfect Math scores'},
            {'file': '3-Blastoise.png', 'label': 'Blastoise', 'req': '3 perfect Math scores'},
        ],
    },
    {
        'name': 'Science Sprouts', 'subject': 'Science',
        'hint': 'Get 100% on Science quizzes to unlock',
        'stages': [
            {'file': '1-Bulbasaur.png', 'label': 'Bulbasaur', 'req': '1 perfect Science score'},
            {'file': '2-Ivysaur.png',   'label': 'Ivysaur',   'req': '2 perfect Science scores'},
            {'file': '3-Venusaur.png',  'label': 'Venusaur',  'req': '3 perfect Science scores'},
        ],
    },
    {
        'name': 'English Explorers', 'subject': 'English',
        'hint': 'Get 100% on English quizzes to unlock',
        'stages': [
            {'file': '1-Pichu.png',   'label': 'Pichu',   'req': '1 perfect English score'},
            {'file': '2-Pikachu.png', 'label': 'Pikachu', 'req': '2 perfect English scores'},
            {'file': '3-Raichu.png',  'label': 'Raichu',  'req': '3 perfect English scores'},
        ],
    },
    {
        'name': 'History Hunters', 'subject': 'Social Studies',
        'hint': 'Get 100% on Social Studies quizzes to unlock',
        'stages': [
            {'file': '1-Charmander.png',  'label': 'Charmander',  'req': '1 perfect Social Studies score'},
            {'file': '2-Charmeleon.png',  'label': 'Charmeleon',  'req': '2 perfect Social Studies scores'},
            {'file': '3-Charizard.png',   'label': 'Charizard',   'req': '3 perfect Social Studies scores'},
        ],
    },
]


#auth views
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        user.profile.is_teacher = form.cleaned_data.get('is_teacher', False)
        user.profile.save()
        login(request, user)
        messages.success(request, f'Welcome to Quizli, {user.username}! 🎉')
        return redirect('home')
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        user = form.get_user()
        messages.success(request, f'Welcome back, {user.username}! 👋')
        return redirect(request.GET.get('next', 'home'))
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, "You've been logged out. See you soon! 👋")
    return redirect('home')


#profile
@login_required
def profile_view(request):
    user    = request.user
    profile = user.profile

    results = (
        Result.objects
        .filter(user=user)
        .select_related('quiz')
        .order_by('quiz__subject', 'quiz__name', '-id')
    )
    grouped_by_subject = _group_results_by_subject(results)

    #assignments - student view
    all_received   = list(Assignment.objects.filter(assigned_to=user).select_related('quiz', 'assigned_by').order_by('-created'))
    pending_assignments = [a for a in all_received if not a.completed]

    #all student data - teacher view
    students_data  = []
    all_quizzes    = []

    if profile.is_teacher:
        all_quizzes   = Quiz.objects.all().order_by('subject', 'name')
        relationships = (
            StudentRelationship.objects
            .filter(teacher=user)
            .select_related('student', 'student__profile')
        )
        student_ids = [r.student_id for r in relationships]

        #batch fetch results and assignments for all students
        all_student_results = (
            Result.objects
            .filter(user_id__in=student_ids)
            .select_related('quiz')
        )
        all_student_assignments = (
            Assignment.objects
            .filter(assigned_by=user, assigned_to_id__in=student_ids)
            .select_related('quiz')
        )

        #index by student ID
        results_by_student = {}
        for r in all_student_results:
            results_by_student.setdefault(r.user_id, []).append(r)

        assignments_by_student  = {}
        for a in all_student_assignments:
            assignments_by_student.setdefault(a.assigned_to_id, []).append(a)

        for rel in relationships:
            student = rel.student
            students_data.append({
                'student':      student,
                'total_taken':  len(results_by_student.get(student.pk, [])),
                'grouped':      _group_results_by_subject(results_by_student.get(student.pk, [])),
                'assignments':  assignments_by_student.get(student.pk, []),
            })

    context = {
        'grouped_by_subject':    grouped_by_subject,
        'pending_assignments':   pending_assignments,
        'pending_count':         len(pending_assignments),
        'assignments_received':  bool(all_received),
        'is_teacher':            profile.is_teacher,
        'current_avatar':        profile.avatar,
        'students_data':         students_data,
        'all_quizzes':           all_quizzes,
        'add_student_form':      AddStudentForm() if profile.is_teacher else None,
    }
    return render(request, 'accounts/profile.html', context)


#avatar
@login_required
def avatar_view(request):
    profile  = request.user.profile
    unlocked = _get_unlocked_avatars(request.user)

    if request.method == 'POST':
        chosen = request.POST.get('avatar')
        if chosen in unlocked:
            profile.avatar = chosen
            profile.save()
            messages.success(request, 'Avatar updated!')
        return redirect('accounts:avatar')

    groups = [
        {
            **group,
            'stages': [
                {**stage, 'is_unlocked': stage['file'] in unlocked, 'is_selected': stage['file'] == profile.avatar}
                for stage in group['stages']
            ],
        }
        for group in AVATAR_GROUPS
    ]
    return render(request, 'accounts/select_avatar.html', {'avatar_groups': groups, 'current_avatar': profile.avatar})


#teacher actions
def _teacher_required(view_func):
    """Redirect non-teachers away from teacher-only views."""
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.profile.is_teacher:
            return redirect('accounts:profile')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper


@_teacher_required
def add_student_view(request):
    if request.method != 'POST':
        return redirect('/accounts/profile/?tab=teacher')
    form = AddStudentForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'Invalid input.')
        return redirect('/accounts/profile/?tab=teacher')

    query   = form.cleaned_data['username_or_email']
    student = User.objects.filter(username=query).first() or User.objects.filter(email=query).first()

    if not student:
        messages.error(request, f'No user found matching "{query}".')
    elif student == request.user:
        messages.error(request, "You can't add yourself as a student.")
    else:
        _, created = StudentRelationship.objects.get_or_create(teacher=request.user, student=student)
        if created:
            messages.success(request, f'{student.username} added to your students!')
        else:
            messages.info(request, f'{student.username} is already in your students.')
    return redirect('/accounts/profile/?tab=teacher')


@_teacher_required
def remove_student_view(request, student_pk):
    if request.method == 'POST':
        StudentRelationship.objects.filter(teacher=request.user, student_id=student_pk).delete()
        messages.info(request, 'Student removed.')
    return redirect('/accounts/profile/?tab=teacher')


@_teacher_required
def assign_quiz_view(request, student_pk):
    student = get_object_or_404(User, pk=student_pk)
    if not StudentRelationship.objects.filter(teacher=request.user, student=student).exists():
        messages.error(request, 'You can only assign quizzes to your own students.')
        return redirect('accounts:profile')
    if request.method == 'POST':
        quiz = get_object_or_404(Quiz, pk=request.POST.get('quiz_id'))
        _, created = Assignment.objects.get_or_create(assigned_by=request.user, assigned_to=student, quiz=quiz)
        if created:
            messages.success(request, f'Assigned "{quiz.name}" to {student.username}!')
        else:
            messages.info(request, f'"{quiz.name}" is already assigned to {student.username}.')
    return redirect('/accounts/profile/?tab=teacher')


@_teacher_required
def unassign_quiz_view(request, assignment_pk):
    if request.method == 'POST':
        get_object_or_404(Assignment, pk=assignment_pk, assigned_by=request.user).delete()
        messages.info(request, 'Assignment removed.')
    return redirect('/accounts/profile/?tab=teacher')


#student scores
@_teacher_required
def student_scores_view(request, student_pk):
    student = get_object_or_404(User, pk=student_pk)
    if not StudentRelationship.objects.filter(teacher=request.user, student=student).exists():
        messages.error(request, 'You can only view scores for your own students.')
        return redirect('accounts:profile')

    results = (
        Result.objects
        .filter(user=student)
        .select_related('quiz')
        .order_by('quiz__subject', 'quiz__name', '-id')
    )
    context = {
        'student':            student,
        'grouped_by_subject': _group_results_by_subject(results),
        'current_avatar':     student.profile.avatar,
    }
    return render(request, 'accounts/student_scores.html', context)