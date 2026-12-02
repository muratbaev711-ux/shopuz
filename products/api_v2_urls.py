from rest_framework.routers import DefaultRouter
from .api_viewsets import ProductsViewSet

router = DefaultRouter()

router.register(
    "products",
    ProductsViewSet,
    basename="product"
)

urlpatterns = router.urls