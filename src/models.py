from typing import Optional
from src.exceptions import NieprawidloweDaneError, StanTurniejuError


class Zawodnik:
    """Reprezentuje uczestnika turnieju szachowego z hermetyzacją stanu."""

    def __init__(self, id_zawodnika: int, imie: str, nazwisko: str, ranking: int = 1000):
        if id_zawodnika <= 0:
            raise NieprawidloweDaneError("ID zawodnika musi być liczbą dodatnią.")
        if not imie or not imie.strip():
            raise NieprawidloweDaneError("Imię zawodnika nie może być puste.")
        if not nazwisko or not nazwisko.strip():
            raise NieprawidloweDaneError("Nazwisko zawodnika nie może być puste.")

        self._id = id_zawodnika
        self._imie = imie.strip()
        self._nazwisko = nazwisko.strip()
        self.ranking = ranking  # wywołuje setter z walidacją
        self._punkty: float = 0.0
        self._historia_kolorow: list[str] = []  # 'W' (białe), 'B' (czarne)
        self._przeciwnicy: list[int] = []

    @property
    def id(self) -> int:
        return self._id

    @property
    def imie(self) -> str:
        return self._imie

    @property
    def nazwisko(self) -> str:
        return self._nazwisko

    @property
    def pelne_imie(self) -> str:
        return f"{self._imie} {self._nazwisko}"

    @property
    def ranking(self) -> int:
        return self._ranking

    @ranking.setter
    def ranking(self, wartosc: int) -> None:
        if not isinstance(wartosc, int) or wartosc < 0:
            raise NieprawidloweDaneError("Ranking musi być nieujemną liczbą całkowitą.")
        self._ranking = wartosc

    @property
    def punkty(self) -> float:
        return self._punkty

    @property
    def historia_kolorow(self) -> list[str]:
        return list(self._historia_kolorow)

    @property
    def przeciwnicy(self) -> list[int]:
        return list(self._przeciwnicy)

    def zarejestruj_partie(self, punkty: float, kolor: Optional[str], id_przeciwnika: Optional[int]) -> None:
        """Aktualizuje dorobek punktowy oraz historię kolorów i przeciwników po partii."""
        if punkty not in (0.0, 0.5, 1.0):
            raise NieprawidloweDaneError("Liczba punktów za partię musi wynosić 0.0, 0.5 lub 1.0.")
        self._punkty += punkty
        if kolor in ("W", "B"):
            self._historia_kolorow.append(kolor)
        if id_przeciwnika is not None:
            self._przeciwnicy.append(id_przeciwnika)

    def __str__(self) -> str:
        return f"{self.pelne_imie} (Ranking: {self._ranking}, Pkt: {self._punkty})"


class Partia:
    """Reprezentuje pojedyncze skojarzenie (stół) w rundzie turniejowej."""

    DOZWOLONE_WYNIKI = ("1-0", "0-1", "0.5-0.5", "1-0 (bye)")

    def __init__(self, nr_stolu: int, bialy: Zawodnik, czarny: Optional[Zawodnik] = None):
        if nr_stolu <= 0:
            raise NieprawidloweDaneError("Numer stołu musi być liczbą dodatnią.")
        if czarny is not None and bialy.id == czarny.id:
            raise NieprawidloweDaneError("Zawodnik nie może grać partii sam ze sobą.")

        self._nr_stolu = nr_stolu
        self._bialy = bialy
        self._czarny = czarny
        self._wynik: Optional[str] = None

        # Automatyczne przyznanie punktu przy pauzie (bye)
        if self._czarny is None:
            self.ustaw_wynik("1-0 (bye)")

    @property
    def nr_stolu(self) -> int:
        return self._nr_stolu

    @property
    def bialy(self) -> Zawodnik:
        return self._bialy

    @property
    def czarny(self) -> Optional[Zawodnik]:
        return self._czarny

    @property
    def wynik(self) -> Optional[str]:
        return self._wynik

    @property
    def czy_zakonczona(self) -> bool:
        return self._wynik is not None

    def ustaw_wynik(self, wynik: str) -> None:
        """Zapisuje wynik partii i przydziela punkty zawodnikom."""
        if self._wynik is not None:
            raise StanTurniejuError("Wynik tej partii został już wprowadzony.")
        if wynik not in self.DOZWOLONE_WYNIKI:
            raise NieprawidloweDaneError(f"Nieprawidłowy wynik partii: {wynik}.")
        if self._czarny is None and wynik != "1-0 (bye)":
            raise NieprawidloweDaneError("Dla pauzy (bye) jedynym poprawnym wynikiem jest '1-0 (bye)'.")

        self._wynik = wynik

        if wynik == "1-0 (bye)":
            self._bialy.zarejestruj_partie(1.0, None, None)
        elif wynik == "1-0":
            self._bialy.zarejestruj_partie(1.0, "W", self._czarny.id)
            self._czarny.zarejestruj_partie(0.0, "B", self._bialy.id)
        elif wynik == "0-1":
            self._bialy.zarejestruj_partie(0.0, "W", self._czarny.id)
            self._czarny.zarejestruj_partie(1.0, "B", self._bialy.id)
        elif wynik == "0.5-0.5":
            self._bialy.zarejestruj_partie(0.5, "W", self._czarny.id)
            self._czarny.zarejestruj_partie(0.5, "B", self._bialy.id)

    def __str__(self) -> str:
        czarny_opis = self._czarny.pelne_imie if self._czarny else "PAUZA (BYE)"
        wynik_opis = self._wynik if self._wynik else "w trakcie"
        return f"Stół {self._nr_stolu}: {self._bialy.pelne_imie} vs {czarny_opis} [{wynik_opis}]"