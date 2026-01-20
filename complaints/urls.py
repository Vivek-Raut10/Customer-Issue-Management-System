
from rest_framework.routers import DefaultRouter
from .views import ComplaintViewSet, ComplaintSourceViewSet

router = DefaultRouter()
router.register('complaints', ComplaintViewSet, basename='complaints')
router.register('sources', ComplaintSourceViewSet, basename='sources')

urlpatterns = router.urls
