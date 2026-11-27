from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Prediction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('customer_id', models.CharField(blank=True, max_length=32)),
                ('tenure', models.PositiveSmallIntegerField()),
                ('monthly_charges', models.DecimalField(decimal_places=2, max_digits=7)),
                ('contract', models.CharField(max_length=16)),
                ('internet_service', models.CharField(max_length=16)),
                ('support_tickets', models.PositiveSmallIntegerField()),
                ('payment_method', models.CharField(max_length=20)),
                ('result', models.CharField(max_length=12)),
                ('probability', models.FloatField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['-created_at']},
        ),
    ]
