from .start import router as start_router
from .premium import router as premium_router
from .payment import router as payment_router
from .admin import router as admin_router

__all__ = ["start_router", "premium_router", "payment_router", "admin_router"]
