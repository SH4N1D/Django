from django.core.management.base import BaseCommand
from classifier.ml import evaluate_demo_model


class Command(BaseCommand):
    help = 'Evaluate the demo churn model on a held-out synthetic sample.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING(
            'These metrics describe generated teaching data only; they do not estimate real-world performance.'
        ))
        for name, value in evaluate_demo_model().items():
            self.stdout.write(f'{name.replace("_", " ").title():<12} {value:.3f}')
