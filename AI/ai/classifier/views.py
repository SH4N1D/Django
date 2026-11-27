import csv
from datetime import timedelta

from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.utils import timezone

from .forms import CustomerForm
from .ml import assess, feature_relevance
from .models import Prediction


def dashboard(request):
    predictions = Prediction.objects.all()[:6]
    total = Prediction.objects.count()
    at_risk = Prediction.objects.filter(result='At risk').count()
    recent = Prediction.objects.filter(created_at__gte=timezone.now() - timedelta(days=7))
    recent_total = recent.count()
    recent_risk = recent.filter(result='At risk').count()
    return render(request, 'classifier/dashboard.html', {
        'predictions': predictions, 'total': total, 'at_risk': at_risk,
        'risk_rate': round(at_risk / total * 100) if total else 0,
        'recent_total': recent_total, 'recent_risk': recent_risk,
        'feature_relevance': feature_relevance(),
    })


def guide(request):
    return render(request, 'classifier/guide.html', {
        'feature_relevance': feature_relevance(),
    })


def predict(request):
    form = CustomerForm(request.POST or None)
    result = None
    if request.method == 'POST' and form.is_valid():
        values = form.cleaned_data
        probability, label = assess(values)
        record = Prediction.objects.create(
            **values, result=label, probability=probability,
        )
        result = record
        form = CustomerForm()
    return render(request, 'classifier/predict.html', {'form': form, 'result': result})


def history(request):
    records = Prediction.objects.all()
    return render(request, 'classifier/history.html', {'predictions': records})


def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="churn-assessments.csv"'
    writer = csv.writer(response)
    writer.writerow(['Customer reference', 'Months', 'Monthly bill', 'Contract', 'Internet', 'Support requests', 'Payment', 'Assessment', 'Risk probability', 'Created'])
    for item in Prediction.objects.all():
        writer.writerow([item.customer_id, item.tenure, item.monthly_charges, item.contract, item.internet_service, item.support_tickets, item.payment_method, item.result, f'{item.probability:.3f}', item.created_at.isoformat()])
    return response


def delete_history(request):
    if request.method == 'POST':
        Prediction.objects.all().delete()
    return redirect('history')
