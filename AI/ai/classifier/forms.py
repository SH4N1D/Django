from django import forms


class CustomerForm(forms.Form):
    customer_id = forms.CharField(label='Customer reference', max_length=32, required=False,
                                  widget=forms.TextInput(attrs={'placeholder': 'e.g. C-1042'}))
    tenure = forms.IntegerField(label='Months with us', min_value=0, max_value=72,
                                initial=12, widget=forms.NumberInput(attrs={'class': 'range-input'}))
    monthly_charges = forms.DecimalField(label='Monthly bill ($)', min_value=0, max_value=1000,
                                         decimal_places=2, initial=72.50)
    contract = forms.ChoiceField(label='Contract type', choices=[('month-to-month', 'Month to month'), ('one-year', 'One year'), ('two-year', 'Two year')])
    internet_service = forms.ChoiceField(label='Internet service', choices=[('fiber', 'Fiber optic'), ('dsl', 'DSL'), ('none', 'No internet')])
    support_tickets = forms.IntegerField(label='Support requests (last 3 months)', min_value=0, max_value=20, initial=1)
    payment_method = forms.ChoiceField(label='Payment method', choices=[('electronic', 'Electronic check'), ('automatic', 'Automatic payment'), ('mailed', 'Mailed check')])
