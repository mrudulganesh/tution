from django.urls import path
from .import views
urlpatterns=[
     path('',views.home,name='home'),
     path('loginpage/',views.loginpage,name='loginpage'),
     path('teacher_signup/',views.teacher_signup,name='teacher_signup'),
     path('student_signup/',views.student_signup,name='student_signup'),
     path('adminpage/',views.adminpage,name='adminpage'),
     path('teacherhome/',views.teacherhome,name='teacherhome'),
     path('studenthome/',views.studenthome,name='studenthome'),
     path('approvedisapprove/',views.approvedisapprove,name='approvedisapprove'),
     path('logout/',views.logout,name='logout'),
     path('Resetpassword/',views.Resetpassword,name='Resetpassword'),

     path('add_teacher/',views.add_teacher,name='add_teacher'),
     path('add_student/',views.add_student,name='add_student'),
     path('login1/',views.login1,name='login1'),
     path('approve/<int:k>',views.approve,name='approve'),
     path('disapprove/<int:k>',views.disapprove,name='disapprove'),
      path('reset/',views.reset,name='reset'),
     #  path('admin_view/',views.admin_view,name='admin_view'),
]