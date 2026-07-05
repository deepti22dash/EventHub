from rest_framework.routers import DefaultRouter

from .views import EventViewSet, ReservationViewSet

router = DefaultRouter()

router.register(
    "events",
    EventViewSet,
    basename="event"
)

router.register(
    "reservations",
    ReservationViewSet,
    basename="reservation"
)

from rest_framework.routers import DefaultRouter
from .views import EventViewSet, ReservationViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet, basename='event')
router.register(r'reservations', ReservationViewSet, basename='reservation')

urlpatterns = router.urls