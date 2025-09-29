from django.urls import path
from . import views

urlpatterns = [
	path('', views.login_view, name='login'),
	path('logout/', views.logout_view, name='logout'),
	# Admin URLs
	path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
	path('add_course/', views.add_course, name='add_course'),
	path('add_student/', views.add_student, name='add_student'),
	path('view_teachers/', views.view_teachers, name='view_teachers'),
	path('edit_teacher/<int:teacher_id>/', views.edit_teacher, name='edit_teacher'),
	path('delete_teacher/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
	path('view_students/', views.view_students, name='view_students'),
	path('delete_student/<int:student_id>/', views.delete_student, name='delete_student'),
	path('edit_student/<int:student_id>/', views.edit_student, name='edit_student'),
	# Teacher URLs
	path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
	path('teacher/profile/', views.teacher_profile, name='teacher_profile'),
	path('teacher/edit_profile/', views.edit_profile, name='edit_profile'),
	path('teacher/signup/', views.teacher_signup, name='teacher_signup'),
]