import pytest
from src.models import Zawodnik, Partia
from src.exceptions import NieprawidloweDaneError, StanTurniejuError


def test_tworzenie_poprawnego_zawodnika():
    z = Zawodnik(1, "Jan", "Kowalski", 1650)
    assert z.id == 1
    assert z.pelne_imie == "Jan Kowalski"
    assert z.ranking == 1650
    assert z.punkty == 0.0


def test_bledne_dane_zawodnika():
    with pytest.raises(NieprawidloweDaneError):
        Zawodnik(0, "Jan", "Kowalski", 1500)
    with pytest.raises(NieprawidloweDaneError):
        Zawodnik(1, "", "Kowalski", 1500)
    with pytest.raises(NieprawidloweDaneError):
        Zawodnik(1, "Jan", "Kowalski", -100)


def test_partia_zwyciestwo_bialych():
    z1 = Zawodnik(1, "Anna", "Nowak", 1800)
    z2 = Zawodnik(2, "Piotr", "Zieliński", 1750)
    partia = Partia(1, z1, z2)

    assert not partia.czy_zakonczona
    partia.ustaw_wynik("1-0")

    assert partia.czy_zakonczona
    assert z1.punkty == 1.0
    assert z2.punkty == 0.0
    assert z1.historia_kolorow == ["W"]
    assert z2.historia_kolorow == ["B"]
    assert z1.przeciwnicy == [2]


def test_partia_pauza_bye():
    z1 = Zawodnik(1, "Marek", "Wiśniewski", 1400)
    partia = Partia(1, z1, None)

    assert partia.czy_zakonczona
    assert partia.wynik == "1-0 (bye)"
    assert z1.punkty == 1.0
    assert z1.historia_kolorow == []


def test_bledy_w_partii():
    z1 = Zawodnik(1, "Anna", "Nowak", 1800)
    z2 = Zawodnik(2, "Piotr", "Zieliński", 1750)

    with pytest.raises(NieprawidloweDaneError):
        Partia(1, z1, z1)  # gra sam ze sobą

    partia = Partia(1, z1, z2)
    with pytest.raises(NieprawidloweDaneError):
        partia.ustaw_wynik("2-0")  # nieznany wynik

    partia.ustaw_wynik("0.5-0.5")
    with pytest.raises(StanTurniejuError):
        partia.ustaw_wynik("1-0")  # próba ponownego wpisania wyniku