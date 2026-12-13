from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Pedido

class formularioRegistro(UserCreationForm):
    username = forms.CharField(
        label="Nombre de usuario",
        max_length=32,
        help_text="Requerido. 32 caracteres o menos. Letras, solamente dígitos y @/./+/-/_ .",
        widget=forms.TextInput(attrs={"autofocus": True, "maxlength": 32, "placeholder": "Ej: Juan_Messin","required": True}),
    )

    nombre = forms.CharField(
        label="Nombre",
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={"maxlength": 50, "placeholder": "Tu nombre", "required": True}),
    )

    email = forms.EmailField(
        label="Correo electrónico",
        max_length=254,
        required=True,
        widget=forms.EmailInput(attrs={"maxlength": 254, "placeholder": "correo@ejemplo.com", "required": True}),
    )

    class Meta:
        model = User
        fields = ("username", "nombre", "email")

    def limpiar_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()
        if not email:
            raise forms.ValidationError("Debes rellenar el correo electrónico.")
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Este correo ya está registrado a una cuenta.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["nombre"].strip()
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user

class formularioPedidos(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['nombre_cliente', 'correo', 'telefono', 'cant_unidades']
        labels = {
            'nombre_cliente': 'Nombre del Cliente',
            'correo': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'cant_unidades': 'Cantidad de Unidades',
        }
        widgets = {
            "nombre_cliente": forms.TextInput(attrs={"maxlength": 50, "required": True}),
            "correo": forms.EmailInput(attrs={"maxlength": 50, "required": True}),
            "telefono": forms.TextInput(attrs={"maxlength": 15, "required": True}),
            "cant_unidades": forms.NumberInput(attrs={"min": 1, "max": 5, "required": True}),
        }

    def __init__(self, *args, **kwargs):
        self.juego = kwargs.pop("juego", None)
        super().__init__(*args, **kwargs)
        if self.juego is not None:
            self.fields["cant_unidades"].label = f"Cantidad (disponible: {self.juego.stock})"

    def clean_cant_unidades(self):
        cantidad = self.cleaned_data.get("cant_unidades")
        if cantidad is None or cantidad < 1 or cantidad > 5:
            raise forms.ValidationError("La cantidad debe estar entre 1 y 5 unidades.")

        if self.juego is not None:
            if self.juego.stock <= 0:
                raise forms.ValidationError("El juego está agotado.")
            if cantidad > self.juego.stock:
                raise forms.ValidationError(f"Solo hay {self.juego.stock} unidades disponibles.")

        return cantidad