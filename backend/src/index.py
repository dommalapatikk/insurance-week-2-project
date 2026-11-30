"""Vercel Python-runtime entry point."""

from fastapi import APIRouter

from compare_insurance_api.api.dependencies import get_compare_premiums, get_list_premium_offers
from compare_insurance_api.api.routes import router
from compare_insurance_api.application.use_cases import ComparePremiums, ListPremiumOffers
from compare_insurance_api.infrastructure.snapshot_repository import SnapshotPremiumRepository
from insurance_evidence.api import app


catalogue = SnapshotPremiumRepository()
comparison = ComparePremiums(catalogue)
offer_pages = ListPremiumOffers(catalogue)
app.dependency_overrides[get_compare_premiums] = lambda: comparison
app.dependency_overrides[get_list_premium_offers] = lambda: offer_pages
comparison_routes = APIRouter()
comparison_routes.routes.extend(
    route for route in router.routes
    if route.path in {"/v1/locations", "/v1/premiums/search", "/v1/premiums/offers"}
)
app.include_router(comparison_routes)

__all__ = ["app"]
