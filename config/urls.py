from django.urls import path
from rest_framework.routers import (
    DefaultRouter
)

from flashcards.views import (
    FlashcardViewSet
)

router = DefaultRouter()

router.register(
    "flashcards",
    FlashcardViewSet
)

urlpatterns = router.urls