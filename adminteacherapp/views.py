
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Course, Student, Teacher
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.views.decorators.http import require_POST, require_http_methods

# Admin edit teacher view
@login_required
@require_http_methods(["GET", "POST"])
def edit_teacher(request, teacher_id):
	teacher = get_object_or_404(Teacher, id=teacher_id)
	user = teacher.user
	courses = Course.objects.all()
	if request.method == 'POST':
		user.username = request.POST.get('username')
		user.first_name = request.POST.get('first_name')
		user.last_name = request.POST.get('last_name')
		user.email = request.POST.get('email')
		user.save()
		teacher.address = request.POST.get('address')
		teacher.age = request.POST.get('age')
		teacher.contact = request.POST.get('contact')
		course_id = request.POST.get('course')
		if course_id and Course.objects.filter(id=course_id).exists():
			teacher.course = Course.objects.get(id=course_id)
		img = request.FILES.get('img')
		if img:
			teacher.img = img
		teacher.save()
		return redirect('view_teachers')
	return render(request, 'admin/edit_teacher.html', {'teacher': teacher, 'user': user, 'courses': courses})

# Teacher dashboard view
@login_required
def teacher_dashboard(request):
	return render(request, 'teacher/dashboard.html', {'user': request.user})

# Delete student view
@login_required
@require_POST
def delete_student(request, student_id):
	student = get_object_or_404(Student, id=student_id)
	student.delete()
	return redirect('view_students')

# Edit student view
@login_required
def edit_student(request, student_id):
	student = get_object_or_404(Student, id=student_id)
	courses = Course.objects.all()
	if request.method == 'POST':
		student.student_name = request.POST.get('student_name')
		student.student_address = request.POST.get('student_address')
		student.student_age = request.POST.get('student_age')
		student.joining_date = request.POST.get('joining_date')
		course_id = request.POST.get('course')
		if course_id and Course.objects.filter(id=course_id).exists():
			student.course = Course.objects.get(id=course_id)
		student.save()
		return redirect('view_students')
	return render(request, 'admin/edit_student.html', {'student': student, 'courses': courses})

# Delete teacher view
@login_required
@require_POST
def delete_teacher(request, teacher_id):
	teacher = get_object_or_404(Teacher, id=teacher_id)
	user = teacher.user
	teacher.delete()
	user.delete()
	return redirect('view_teachers')

# Teacher signup view
def teacher_signup(request):
	courses = Course.objects.all()
	if request.method == 'POST':
		first_name = request.POST.get('first_name')
		last_name = request.POST.get('last_name')
		username = request.POST.get('username')
		email = request.POST.get('email')
		password1 = request.POST.get('password1')
		password2 = request.POST.get('password2')
		address = request.POST.get('address')
		age = request.POST.get('age')
		contact = request.POST.get('contact')
		course_id = request.POST.get('course')
		img = request.FILES.get('img')

		if password1 != password2:
			return render(request, 'signup.html', {'error': 'Passwords do not match.', 'courses': courses})
		if User.objects.filter(username=username).exists():
			return render(request, 'signup.html', {'error': 'Username already exists.', 'courses': courses})
		if User.objects.filter(email=email).exists():
			return render(request, 'signup.html', {'error': 'Email already exists.', 'courses': courses})
		if not course_id or not Course.objects.filter(id=course_id).exists():
			return render(request, 'signup.html', {'error': 'Please select a valid course.', 'courses': courses})

		user = User.objects.create(
			username=username,
			email=email,
			password=make_password(password1),
			first_name=first_name,
			last_name=last_name
		)
		course = Course.objects.get(id=course_id)
		Teacher.objects.create(
			user=user,
			course=course,
			address=address,
			age=age,
			contact=contact,
			img=img
		)
		return redirect('login')
	return render(request, 'signup.html', {'courses': courses})

def login_view(request):
	if request.method == 'POST':
		username = request.POST['username']
		password = request.POST['password']
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			if user.is_superuser:
				return redirect('admin_dashboard')
			else:
				return redirect('teacher_profile')
		else:
			return render(request, 'login.html', {'error': 'Invalid credentials'})
	return render(request, 'login.html')

def logout_view(request):
	logout(request)
	return redirect('login')

# Admin views
def admin_dashboard(request):
	course_count = Course.objects.count()
	student_count = Student.objects.count()
	teacher_count = Teacher.objects.count()
	teachers = Teacher.objects.all()
	return render(request, 'admin/dashboard.html', {
		'course_count': course_count,
		'student_count': student_count,
		'teacher_count': teacher_count,
		'teachers': teachers,
	})

@login_required
def add_course(request):
	if request.method == 'POST':
		course_name = request.POST.get('course_name')
		course_fee = request.POST.get('course_fee')
		if course_name and course_fee:
			Course.objects.create(course_name=course_name, fee=course_fee)
			return redirect('admin_dashboard')
		else:
			return render(request, 'admin/add_course.html', {'error': 'Please provide both course name and fee.'})
	return render(request, 'admin/add_course.html')

@login_required
def add_student(request):
	courses = Course.objects.all()
	if request.method == 'POST':
		student_name = request.POST.get('student_name')
		student_address = request.POST.get('student_address')
		student_age = request.POST.get('student_age')
		joining_date = request.POST.get('joining_date')
		course_id = request.POST.get('course')
		course = Course.objects.get(id=course_id) if course_id else None
		if student_name and student_address and joining_date:
			Student.objects.create(
				student_name=student_name,
				student_address=student_address,
				student_age=student_age if student_age else None,
				joining_date=joining_date,
				course=course
			)
			return redirect('admin_dashboard')
		else:
			return render(request, 'admin/add_student.html', {'courses': courses, 'error': 'Please fill all required fields.'})
	return render(request, 'admin/add_student.html', {'courses': courses})

@login_required
def view_teachers(request):
	teachers = Teacher.objects.all()
	return render(request, 'admin/view_teachers.html', {'teachers': teachers})

@login_required
def view_students(request):
	students = Student.objects.all()
	courses = Course.objects.all()
	return render(request, 'admin/view_students.html', {'students': students, 'courses': courses})

# Teacher views
@login_required
def teacher_profile(request):
	teacher = Teacher.objects.filter(user=request.user).first()
	return render(request, 'teacher/profile.html', {'user': request.user, 'teacher': teacher})

@login_required
def edit_profile(request):
	teacher = Teacher.objects.filter(user=request.user).first()
	courses = Course.objects.all()
	if request.method == 'POST':
		user = request.user
		user.username = request.POST.get('username')
		user.first_name = request.POST.get('first_name')
		user.last_name = request.POST.get('last_name')
		user.email = request.POST.get('email')
		user.save()
		if teacher:
			teacher.address = request.POST.get('address')
			teacher.age = request.POST.get('age')
			teacher.contact = request.POST.get('contact')
			course_id = request.POST.get('course')
			if course_id and Course.objects.filter(id=course_id).exists():
				teacher.course = Course.objects.get(id=course_id)
			img = request.FILES.get('img')
			if img:
				teacher.img = img
			teacher.save()
		return redirect('teacher_profile')
	return render(request, 'teacher/edit_profile.html', {'user': request.user, 'teacher': teacher, 'courses': courses})
