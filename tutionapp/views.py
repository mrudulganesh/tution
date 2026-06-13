from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Students,Teachers,CustomUser
from django.contrib.auth import authenticate,login,logout
from django.contrib import auth
from django.db.models import Q
import random
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.hashers import check_password


# Create your views here.
def home(request):
    return render(request,'home.html')
def loginpage(request):
    return render(request,'loginpage.html')
def teacher_signup(request):
    return render(request,'teacher_signup.html')
def student_signup(request):
    return render(request,'student_signup.html')
def teacherhome(request):
    return render(request,'teacherhome.html')
def studenthome(request):
    return render(request,'studenthome.html')
def Resetpassword(request):
    return render(request,'Resetpassword.html')

def adminpage(request):
    unapproved_count = CustomUser.objects.filter(status=0).count()
    count = unapproved_count-1

    return render(request, 'adminpage.html', {
        'unapproved_count':count
    })
    # return render(request,'adminpage.html')

def approvedisapprove(request):
    users = CustomUser.objects.filter(~Q(user_type="1"))
    unapproved_count = CustomUser.objects.filter(status=0).count()
    count = unapproved_count-1
    print(count)
    return render(request,'approvedisapprove.html',{'users':users,'unapproved_count':count})

def add_teacher(request):
    if request.method =='POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        age = request.POST['age']
        fname = request.POST['fname']
        email = request.POST['email']
        pnumber = request.POST['pnumber']
        user_type = request.POST['text']
        sel = request.POST['sel']
        image = request.FILES.get('file')

        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,"Username already exists.Please choose another.")
            return redirect('teacher_signup')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,"Email already exists.Please choose another.")
            return redirect('teacher_signup')
        
        if not email.endswith('.com'):
            messages.success(request,"Invalid email.")
            return redirect('teacher_signup')
        
        user = CustomUser.objects.create_user(
            username=username,
            first_name = fname,
            last_name = lname,
            email=email,
            user_type=user_type
        )
        user.save()

        tea = Teachers(
            user=user,
            course =sel,
            Age=age,
            Phone_number = pnumber,
            Image=image
        )
        tea.save()
        messages.success(request,'Teacher Registration successfull! Please wait for admin approval.')
        return redirect('loginpage')
    

def add_student(request):
    if request.method =='POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        age = request.POST['age']
        fname = request.POST['fname']
        email = request.POST['email']
        snumber = request.POST['snumber']
        user_type = request.POST['text']
        sel = request.POST['sel']
        image = request.FILES.get('file')
        

        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,"Username already exists.Please choose another.")
            return redirect('student_signup')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,"Email already exists.Please choose another.")
            return redirect('student_signup')
        
        if not email.endswith('.com'):
            messages.success(request,"Invalid email.")
            return redirect('student_signup')
        
        user = CustomUser.objects.create_user(
            username=username,
            first_name = fname,
            last_name = lname,
            email=email,
            user_type=user_type
        )
        user.save()

        std = Students(
            user=user,
            course=sel,
            Age=age,
            Phone_number=snumber,
            Image=image
        )
        std.save()
        messages.success(request,'Student Registration successfull! Please wait for admin approval.')
        return redirect('loginpage')
    
def login1(request):
    if request.method=='POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username,password=password)

        if user is not None:
            if user.user_type=='1':
                login(request,user)
                return redirect('adminpage')
            elif user.user_type=='2':
                login(request,user)
                return redirect('teacherhome')
            elif user.user_type=='3':
                login(request,user)
                return redirect('studenthome')
            
        else:
            messages.error(request,"Invalid username or password")
            return redirect('loginpage')
        
def logout(request):
    auth.logout(request)
    return redirect('loginpage')
# def admin_view(request):
#     unapprove_count = CustomUser.objects.filter(status=0).count()
#     count = unapprove_count-1
#     return render(request,'sidenavbar.html',{'unapprove_count':count})

def approve(request,k):
    user = CustomUser.objects.get(id=k)
    user.status = 1
    user.save()

    if user.user_type == '2':
        tea = Teachers.objects.get(user=k)
        password = str(random.randint(100000,999999))
        # print(password)
        user.set_password(password)
        user.save()

        send_mail(
            'Admin approved',
            f'Username: {user.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [user.email]
        )
        messages.info(request,'Teacher approved.')

    elif user.user_type == '3':
        std = Students.objects.get(user=k)
        password = str(random.randint(100000,999999))
        # print(password)
        user.set_password(password)
        user.save()

        send_mail(
            'Admin approved',
            f'Username: {user.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [user.email]
        )
        messages.info(request,'Student approved.')
    return redirect('approvedisapprove')

# def disapprove(request,k):
#     user = CustomUser.objects.get(id=k)
#     if user.user_type == '2':
#         Teachers.objects.filter(user=k).delete()
#     elif user.user_type == '3':
#         Students.objects.filter(user=k).delete()
#     user.delete()
#     messages.success(request,'Deleted successfully!')
#     return redirect('approvedisapprove')
def disapprove(request, k):
    user = CustomUser.objects.get(id=k)

    if user.user_type == '2':
        message = 'Teacher disapproved!'
        Teachers.objects.filter(user=user).delete()

    elif user.user_type == '3':
        message = 'Student disapproved!'
        Students.objects.filter(user=user).delete()

    user.delete()
    messages.error(request, message)

    return redirect('approvedisapprove')

# def reset(request):
#     if request.method=='POST':
#         cpassword = request.POST['cpassword']
#         npassword = request.POST['npassword']
#         cnpassword = request.POST['cnpassword']
#         user = request.user.id
#         tsr = CustomUser.objects.get(id=user)

#         if not check_password(cpassword,tsr.password):
#             messages.error(request,'Current password is incorrect!')
#             return redirect('Resetpassword')
#         if npassword==cpassword:
#             if len(npassword) < 6 or not any(char.isupper() for char in npassword) \
#              or not any(char.isdigit() for char in npassword) \
#              or not any(char in '!@#$%^&*()_+-=[]{}|:;,.<>?/~' for char in npassword):
#              messages.error(request,'Password must be at least 6 characters long and contain at least one special characters')
#              return redirect('Resetpassword')
#             else:
#              tsr.password = npassword
#              tsr.set_password(npassword)
#              tsr.save()
#              messages.info(request,'Password changed')
#              return redirect('loginpage')
#         else:
#             messages.info(request,"New password and confirm password do not match")
#             return redirect('Resetpassword')
def reset(request):
    if request.method == 'POST':
        cpassword = request.POST['cpassword']
        npassword = request.POST['npassword']
        cnpassword = request.POST['cnpassword']

        tsr = CustomUser.objects.get(id=request.user.id)

        # Check current password
        if not check_password(cpassword, tsr.password):
            messages.error(request, 'Current password is incorrect!')
            return redirect('Resetpassword')

        # Check new password and confirm password
        if npassword != cnpassword:
            messages.error(request, "New password and confirm password do not match")
            return redirect('Resetpassword')

        # Validate password strength
        if (
            len(npassword) < 6
            or not any(char.isupper() for char in npassword)
            or not any(char.isdigit() for char in npassword)
            or not any(char in '!@#$%^&*()_+-=[]{}|:;,.<>?/~' for char in npassword)
        ):
            messages.error(
                request,
                'Password must be at least 6 characters long and contain at least one uppercase letter, one number, and one special character.'
            )
            return redirect('Resetpassword')

        # Prevent using same password
        if check_password(npassword, tsr.password):
            messages.error(request, 'New password cannot be the same as the current password.')
            return redirect('Resetpassword')

        tsr.set_password(npassword)
        tsr.save()

        messages.success(request, 'Password changed successfully.')
        return redirect('loginpage')
        
        