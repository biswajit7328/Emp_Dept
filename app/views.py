from django.shortcuts import render

from app.models import *
from django.http import HttpResponse


def insert_Dept(request):
    dpt=int(input('write Dept_no:'))
    dn=input('write dept_name:')
    dl=input('write dept_loc:')
    TDO=Dept.objects.get_or_create(Dept_no=dpt,Dept_name=dn,Loc=dl)
    if TDO[1]:
        return HttpResponse('new dept object is created')
    else:
        return HttpResponse('Dept is already Present')


def insert_Emp(request):
    Dpt=int(input('Write Dept_no:'))
    LDO=Dept.objects.filter(Dept_no=Dpt)
    if LDO:
        DO=LDO[0]
        En=int(input('write Employee number:'))
        Enm=input('write Employee name:')
        sl=int(input('write Employee Salary:'))
        jb=input('write Employee Job:')
        hd=input('write Employee Hiredat:e')

        cm=input('write Employee Commision:')
        if cm:
            cm=int(cm)
        else:
            cm=None

        Mgr=input('write Employee Manager_no:')   
        if Mgr:
            LMO=Emp.objects.filter(Emp_no=int(Mgr))
            if LMO:
                MO=LMO[0]
            else:
                MO=None
        else:
            MO=None



        LEO=Emp.objects.filter(Emp_no=En)
        if LEO:
            return HttpResponse('Employee aalready exist')
        else:
            EO = Emp(Emp_no=En,Emp_name=Enm,Salary=sl,Job=jb,Hiredate=hd,Commision=cm,Dept_no=DO,Mgr=MO)
            EO.save()
            return HttpResponse('Employee created')
    else:
        return HttpResponse('Department not found')
