from django.urls import path
from . import skeptical_analysis

urlpatterns = [
    path("skeptical_analysis/", skeptical_analysis.skeptical_analysis, name="skeptical_analysis"),
]
