from django import forms
from .models import empProfile

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = empProfile
        fields = [
            "phone_number",
            "address",
            "state",
            "zip_code",
        ]

        widgets = {
            "address": forms.Textarea(
                attrs={"rows": 3}
            ),
        }

# class ProfileFormAdmin(forms.ModelForm):
#     class Meta:
#         model = empProfile
#         exclude = ["user"]

#         widgets = {
#             "date_hired": forms.DateInput(
#                 attrs={"type": "date"}
#             ),
#             "address": forms.Textarea(
#                 attrs={"rows": 3}
#             ),
#             "is_address_verified": forms.CheckboxInput(),
#             "is_email_verified": forms.CheckboxInput(),
#             "is_phone_verified": forms.CheckboxInput(),
#             "is_background_check_completed": forms.CheckboxInput(),
#             "is_aadhar_verified": forms.CheckboxInput(),
#             "is_active": forms.CheckboxInput(),
#         }

class ProfileFormAdmin(forms.ModelForm):
    class Meta:
        model = empProfile
        exclude = ["user"]

        widgets = {
            "date_hired": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "address": forms.Textarea(
                attrs={"rows": 3, "class": "form-control"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs.setdefault("class", "form-control")