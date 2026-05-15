from django.shortcuts import render
from django.db.models import Sum
from django.db.models.functions import ExtractYear
from django.db.models.functions import ExtractMonth
from django.db.models.functions import ExtractDay
from .models import Expense
# Create your views here.

MONTHS = {
    1: 'Январь',
    2: 'Февраль',
    3: 'Март',
    4: 'Апрель',
    5: 'Май',
    6: 'Июнь',
    7: 'Июль',
    8: 'Август',
    9: 'Сентябрь',
    10: 'Октябрь',
    11: 'Ноябрь',
    12: 'Декабрь',
}


def home(request):
    years = (
        Expense.objects
        .annotate(year = ExtractYear('created_at'))
        .values('year')
        .annotate(total=Sum('amount'))
        .order_by('-year')
    )
    context = {'years': years}
    return render(request, 'expenses/home.html', context)


def year_detail(request, year):
    expenses= Expense.objects.filter(created_at__year=year)
    total_year = expenses.aggregate(
        total=Sum('amount')
    )['total']
    months = (
        expenses
        .annotate(month = ExtractMonth('created_at'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )
    for month in months:
        month['name'] = MONTHS[month['month']]
    context = {
        'year': year,
        'total_year': total_year,
        'months': months,
    }
    return render(request, 'expenses/year_detail.html', context)


def month_detail(requset, year, month):
    expenses = Expense.objects.filter(created_at__year=year, created_at__month=month)
    total_month = expenses.aggregate(total=Sum('amount'))['total']
    days = (expenses.annotate(day=ExtractDay('created_at')).values('day').annotate(total=Sum('amount')).order_by('day'))
    context = {
        'year': year,
        'month': month,
        'month_name': MONTHS[month],
        'total_month': total_month,
        'days': days,
    }
    return render(requset, 'expenses/month_detail.html', context)