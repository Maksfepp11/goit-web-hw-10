from django.shortcuts import render, redirect
from django.views import View
from .forms import RegisterForm

class RegisterView(View):
    form_class = RegisterForm
    template_name = "users/register.html"

    def get(self, request):
        return render(request, self.template_name, {"form": self.form_class})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            form.save()
            return redirect(to="login")
        return render(request, self.template_name, {"form": form})