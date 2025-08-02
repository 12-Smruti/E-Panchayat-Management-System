from datetime import datetime

from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from app import admin
from app.models import *


def index(request):
    try:
        return render(request, 'app/index.html')
    except Exception as ex:
        return render(request, 'app/index.html', {'message': ex})


def committee(request):
    try:
        ds = Member.objects.all()
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            members = paginator.page(page_number)
        except PageNotAnInteger:
            members = paginator.page(1)
        except EmptyPage:
            members = paginator.page(paginator.num_pages)
        return render(request, 'app/members.html', {'members': members})
    except Exception as ex:
        return render(request, 'app/members.html', {'message': ex})


def registration(request):
    if request.method == 'POST':
        try:
            villager = Villager()
            villager.mobile = str(request.POST.get('mobile')).strip()
            villager.name = request.POST.get('name')
            villager.address = request.POST.get('address')
            villager.password = str(request.POST.get('password')).strip()
            villager.save(force_insert=True)
            message = 'Villager registration done'
        except Exception as ex:
            message = ex
        return render(request, 'app/registration.html', {'message': message})
    else:
        return render(request, 'app/registration.html')


def login(request):
    try:
        if request.method == 'POST':
            mobile = str(request.POST.get("mobile")).strip()
            password = str(request.POST.get("password")).strip()
            role = str(request.POST.get("role")).strip()
            if role == 'head':
                if mobile == admin.mobile and password == admin.password:
                    request.session['hlogin'] = True
                    return redirect(addmember)
            elif role == 'member':
                member = Member.objects.get(mobile=mobile)
                if member.password == password:
                    request.session['mlogin'] = True
                    request.session['mmobile'] = mobile
                    request.session['mname'] = member.name
                    return redirect(viewcomplaints)
            else:
                villager = Villager.objects.get(mobile=mobile)
                if villager.password == password:
                    request.session['vlogin'] = True
                    request.session['vmobile'] = mobile
                    request.session['vname'] = villager.name
                    request.session['vaddress'] = villager.address
                    return redirect(addcomplaint)
            message = 'Invalid username or password..Please try again'
            return render(request, 'app/login.html', {'message': message})
        else:
            request.session['hlogin'] = False
            request.session['mlogin'] = False
            request.session['vlogin'] = False
            return render(request, 'app/login.html')
    except Member.DoesNotExist:
        message = 'Invalid username or password..Please try again'
    except Villager.DoesNotExist:
        message = 'Invalid username or password..Please try again'
    except Exception as ex:
        message = ex
    return render(request, 'app/login.html', {'message': message})


def addmember(request):
    if 'hlogin' in request.session and request.session['hlogin']:
        if request.method == 'POST':
            try:
                if request.FILES:
                    mobile = str(request.POST.get('mobile')).strip()
                    password = str(request.POST.get('password')).strip()
                    photo = request.FILES['photo']
                    with open(f'media/members/{mobile}.jpg', 'wb') as fw:
                        fw.write(photo.read())
                    member = Member()
                    member.mobile = mobile
                    member.name = request.POST.get('name')
                    member.designation = request.POST.get('designation')
                    member.email = str(request.POST.get('email')).strip()
                    member.password = password
                    member.save(force_insert=True)
                    message = 'Member added successfully'
                else:
                    raise Exception('Photo uploading error')
            except Exception as ex:
                message = ex
            return render(request, 'head/addmember.html', {'message': message})
        else:
            return render(request, 'head/addmember.html')
    else:
        return redirect(login)


def viewmembers(request):
    if 'hlogin' in request.session and request.session['hlogin']:
        if request.method == 'POST':
            mobile = str(request.POST.get('mobile')).strip()
            member = Member.objects.get(mobile=mobile)
            member.delete()
        ds = Member.objects.all()
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            members = paginator.page(page_number)
        except PageNotAnInteger:
            members = paginator.page(1)
        except EmptyPage:
            members = paginator.page(paginator.num_pages)
        return render(request, 'head/viewmembers.html', {'members': members})
    else:
        return redirect(login)


def viewvillagers(request):
    if 'hlogin' in request.session and request.session['hlogin']:
        ds = Villager.objects.all()
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            villagers = paginator.page(page_number)
        except PageNotAnInteger:
            villagers = paginator.page(1)
        except EmptyPage:
            villagers = paginator.page(paginator.num_pages)
        return render(request, 'head/viewvillagers.html', {'villagers': villagers})
    else:
        return redirect(login)


def addcomplaint(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        if request.method == 'POST':
            try:
                id = datetime.now().strftime('%d%m%y%I%M%S')
                complaint = Complaint()
                complaint.id = id
                complaint.mobile = request.session['vmobile']
                complaint.name = request.session['vname']
                complaint.address = request.session['vaddress']
                complaint.complaints = request.POST.get('complaints')
                complaint.feedback = 'pending'
                complaint.save(force_insert=True)
                message = 'Compliant registered successfully'
            except Exception as ex:
                message = ex
            return render(request, 'villager/addcomplaint.html', {'message': message})
        else:
            return render(request, 'villager/addcomplaint.html')
    else:
        return redirect(login)


def viewcomplaints(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        mmobile = request.session['mmobile']
        if request.method == 'POST':
            id = str(request.POST.get('id')).strip()
            complaint = Complaint.objects.get(id=id)
            complaint.feedback = request.POST.get('feedback')
            complaint.mmobile = mmobile
            complaint.mname = request.session['mname']
            complaint.save(force_update=True)
        ds = Complaint.objects.filter(Q(mmobile=mmobile) | Q(feedback='pending'))
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            complaints = paginator.page(page_number)
        except PageNotAnInteger:
            complaints = paginator.page(1)
        except EmptyPage:
            complaints = paginator.page(paginator.num_pages)
        return render(request, 'member/viewcomplaints.html', {'complaints': complaints})
    else:
        return redirect(login)


def viewfeedback(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        mobile = request.session['vmobile']
        ds = Complaint.objects.filter(mobile=mobile)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            complaints = paginator.page(page_number)
        except PageNotAnInteger:
            complaints = paginator.page(1)
        except EmptyPage:
            complaints = paginator.page(paginator.num_pages)
        return render(request, 'villager/viewfeedback.html', {'complaints': complaints})
    else:
        return redirect(login)


def applybc(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        if request.method == 'POST':
            try:
                id = datetime.now().strftime('%d%m%y%I%M%S')
                bc = BirthCertificate()
                bc.id = id
                bc.mobile = request.session['vmobile']
                bc.name = request.session['vname']
                bc.address = request.session['vaddress']
                bc.bname = request.POST.get('bname')
                bc.mname = request.POST.get('mname')
                bc.fname = request.POST.get('fname')
                bc.bdate = datetime.strptime(request.POST.get('bdate'), '%Y-%m-%d').strftime('%d %b %Y')
                bc.bplace = request.POST.get('bplace')
                bc.bgender = request.POST.get('bgender')
                bc.bstatus = 0
                bc.save(force_insert=True)
                message = 'Application sent successfully'
            except Exception as ex:
                message = ex
            return render(request, 'villager/applybc.html', {'message': message})
        else:
            return render(request, 'villager/applybc.html')
    else:
        return redirect(login)


def viewbc(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        mobile = request.session['vmobile']
        ds = BirthCertificate.objects.filter(mobile=mobile, bstatus=1)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            bcs = paginator.page(page_number)
        except PageNotAnInteger:
            bcs = paginator.page(1)
        except EmptyPage:
            bcs = paginator.page(paginator.num_pages)
        return render(request, 'villager/viewbc.html', {'bcs': bcs})
    else:
        return redirect(login)


def uploadbc(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        if request.method == 'POST':
            if request.FILES:
                id = str(request.POST.get('id')).strip()
                bcpdf = request.FILES['bcpdf']
                with open(f'media/bc/{id}.pdf', 'wb') as fw:
                    fw.write(bcpdf.read())
                bc = BirthCertificate.objects.get(id=id)
                bc.bstatus = 1
                bc.save(force_update=True)
        ds = BirthCertificate.objects.filter(bstatus=0)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            bcs = paginator.page(page_number)
        except PageNotAnInteger:
            bcs = paginator.page(1)
        except EmptyPage:
            bcs = paginator.page(paginator.num_pages)
        return render(request, 'member/uploadbc.html', {'bcs': bcs})
    else:
        return redirect(login)


def downloadbc(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        ds = BirthCertificate.objects.filter(bstatus=1)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            bcs = paginator.page(page_number)
        except PageNotAnInteger:
            bcs = paginator.page(1)
        except EmptyPage:
            bcs = paginator.page(paginator.num_pages)
        return render(request, 'member/downloadbc.html', {'bcs': bcs})
    else:
        return redirect(login)


def applydc(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        if request.method == 'POST':
            try:
                id = datetime.now().strftime('%d%m%y%I%M%S')
                dc = DeathCertificate()
                dc.id = id
                dc.mobile = request.session['vmobile']
                dc.name = request.session['vname']
                dc.address = request.session['vaddress']
                dc.dname = request.POST.get('dname')
                dc.ddate = datetime.strptime(request.POST.get('ddate'), '%Y-%m-%d').strftime('%d %b %Y')
                dc.dplace = request.POST.get('dplace')
                dc.dgender = request.POST.get('dgender')
                dc.dage = request.POST.get('dage')
                dc.dcause = request.POST.get('dcause')
                dc.dstatus = 0
                dc.save(force_insert=True)
                message = 'Application sent successfully'
            except Exception as ex:
                message = ex
            return render(request, 'villager/applydc.html', {'message': message})
        else:
            return render(request, 'villager/applydc.html')
    else:
        return redirect(login)


def viewdc(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        mobile = request.session['vmobile']
        ds = DeathCertificate.objects.filter(mobile=mobile, dstatus=1)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            dcs = paginator.page(page_number)
        except PageNotAnInteger:
            dcs = paginator.page(1)
        except EmptyPage:
            dcs = paginator.page(paginator.num_pages)
        return render(request, 'villager/viewdc.html', {'dcs': dcs})
    else:
        return redirect(login)


def changepassvillager(request):
    if 'vlogin' in request.session and request.session['vlogin']:
        try:
            message = ''
            if request.method == 'POST':
                mobile = request.session['vmobile']
                villager = Villager.objects.get(mobile=mobile)
                oldpassword = str(request.POST.get('oldpassword')).strip()
                newpassword = str(request.POST.get('newpassword')).strip()
                if villager.password == oldpassword:
                    villager.password = newpassword
                    villager.save(force_update=True)
                    message = 'Password changed successfully'
                else:
                    raise Exception('Password not match')
        except Exception as ex:
            message = ex
        return render(request, 'villager/changepass.html', {'message': message})
    else:
        return redirect(login)


def uploaddc(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        if request.method == 'POST':
            if request.FILES:
                id = str(request.POST.get('id')).strip()
                dcpdf = request.FILES['dcpdf']
                with open(f'media/dc/{id}.pdf', 'wb') as fw:
                    fw.write(dcpdf.read())
                dc = DeathCertificate.objects.get(id=id)
                dc.dstatus = 1
                dc.save(force_update=True)
        ds = DeathCertificate.objects.filter(dstatus=0)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            dcs = paginator.page(page_number)
        except PageNotAnInteger:
            dcs = paginator.page(1)
        except EmptyPage:
            dcs = paginator.page(paginator.num_pages)
        return render(request, 'member/uploaddc.html', {'dcs': dcs})
    else:
        return redirect(login)


def downloaddc(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        ds = DeathCertificate.objects.filter(dstatus=1)
        page_number = request.GET.get('page')
        paginator = Paginator(ds, 5)
        try:
            dcs = paginator.page(page_number)
        except PageNotAnInteger:
            dcs = paginator.page(1)
        except EmptyPage:
            dcs = paginator.page(paginator.num_pages)
        return render(request, 'member/downloaddc.html', {'dcs': dcs})
    else:
        return redirect(login)


def changepassmember(request):
    if 'mlogin' in request.session and request.session['mlogin']:
        try:
            message = ''
            if request.method == 'POST':
                mobile = request.session['mmobile']
                member = Member.objects.get(mobile=mobile)
                oldpassword = str(request.POST.get('oldpassword')).strip()
                newpassword = str(request.POST.get('newpassword')).strip()
                if member.password == oldpassword:
                    member.password = newpassword
                    member.save(force_update=True)
                    message = 'Password changed successfully'
                else:
                    raise Exception('Password not match')
        except Exception as ex:
            message = ex
        return render(request, 'member/changepass.html', {'message': message})
    else:
        return redirect(login)
