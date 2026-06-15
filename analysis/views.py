from django.shortcuts import render
from textblob import TextBlob
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import SentimentRequestSerializer


def home(request):
    return render(request, "analysis/index.html")


class SentimentAnalysisView(APIView):
    def post(self, request):
        serializer = SentimentRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        text = serializer.validated_data["text"]
        analysis = TextBlob(text).sentiment

        if analysis.polarity > 0:
            label = "positive"
        elif analysis.polarity < 0:
            label = "negative"
        else:
            label = "neutral"

        return Response(
            {
                "text": text,
                "sentiment": label,
                "polarity": round(analysis.polarity, 4),
                "subjectivity": round(analysis.subjectivity, 4),
            },
            status=status.HTTP_200_OK,
        )
