from django.utils import timezone
from datetime import timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import F, ExpressionWrapper, IntegerField
from matches.models import MatchPerformance  # Import your existing performance model
from match_management.serializers import MatchPerformanceSerializer # Import your serializer

class AutoTeamOfTheWeekView(APIView):
    def get(self, request):
        # 1. Filter performances from the last 7 days
        one_week_ago = timezone.now() - timedelta(days=7)
        
        # 2. Query performances and calculate a "Power Score"
        # Score = (Goals * 5) + (Assists * 3) + (Saves * 2) - (Yellow Card * 1)
        top_performances = MatchPerformance.objects.filter(
            match__match_date__gte=one_week_ago
        ).annotate(
            power_score=ExpressionWrapper(
                (F('goals') * 5) + (F('assists') * 3) + (F('saves') * 2) - (F('red_cards') * 1),
                output_field=IntegerField()
            )
        ).order_by('-power_score')

        # 3. Formulate the 4-3-3 Squad
        totw_squad = {
            "formation": "4-3-3",
            "goalkeeper": None,
            "defenders": [],
            "midfielders": [],
            "forwards": []
        }

        for p in top_performances:
            pos = p.player.position # Uses your Player model's position ('GK', 'DF', etc.)
            player_data = MatchPerformanceSerializer(p).data

            if pos == 'GK' and not totw_squad["goalkeeper"]:
                totw_squad["goalkeeper"] = player_data
            
            elif pos == 'DF' and len(totw_squad["defenders"]) < 4:
                totw_squad["defenders"].append(player_data)
            
            elif pos == 'MF' and len(totw_squad["midfielders"]) < 3:
                totw_squad["midfielders"].append(player_data)
            
            elif pos == 'FW' and len(totw_squad["forwards"]) < 3:
                totw_squad["forwards"].append(player_data)

            # Exit loop once we have a full 11
            if (totw_squad["goalkeeper"] and len(totw_squad["defenders"]) == 4 and 
                len(totw_squad["midfielders"]) == 3 and len(totw_squad["forwards"]) == 3):
                break

        return Response(totw_squad)