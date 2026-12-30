from django import forms
from .models import Task


class TaskForm(forms.ModelForm):

    priority = forms.ChoiceField(
        choices=Task.PRIORITY_CHOICES,
        required=False,
        initial="medium"
    )

    class Meta:
        model = Task

        fields = [
            "title",
            "description",
            "priority",
            "due_date",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "placeholder": "What needs to be done?",
                "maxlength": "200",
            }),

            "description": forms.Textarea(attrs={
                "placeholder": "Add task details...",
                "rows": 3,
            }),

            "priority": forms.Select(),

            "due_date": forms.DateInput(attrs={
                "type": "date",
            }),
        }