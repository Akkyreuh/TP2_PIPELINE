"""Fetchers pour les APIs."""
from .openfoodfacts import OpenFoodFactsFetcher
from .adresse import AdresseFetcher

__all__ = ["OpenFoodFactsFetcher", "AdresseFetcher"]
