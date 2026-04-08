from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(label='Nombre', max_length=30,widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Email',widget=forms.EmailInput(attrs={'class': 'form-control','placeholder':'ejemplo@123.com'}))        
    consulta = forms.CharField(label='Consulta', widget=forms.Textarea(attrs={'class': 'form-control','rows': 5}))