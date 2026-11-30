class BladTurniejuError(Exception):
    """Bazowy wyjątek dla błędów związanych z logiką turnieju."""
    pass


class NieprawidloweDaneError(BladTurniejuError):
    """Rzucany przy próbie podania błędnych danych (np. zły ranking, pusty tekst)."""
    pass


class StanTurniejuError(BladTurniejuError):
    """Rzucany przy akcji niedozwolonej w obecnym stanie (np. dodanie gracza po starcie)."""
    pass


class ZaMaloZawodnikowError(BladTurniejuError):
    """Rzucany przy próbie rozpoczęcia turnieju z liczbą graczy mniejszą niż 2."""
    pass


class BladSilnikaJaVaFoError(BladTurniejuError):
    """Rzucany, gdy zewnętrzny silnik kojarzeń JaVaFo zgłosi błąd lub nie odpowiada."""
    pass