from django.contrib import admin
from .models import Match,MatchPerformance,MatchStatistics

admin.site.register(Match)
admin.site.register(MatchPerformance)
admin.site.register(MatchStatistics)