# Ściana zewnętrzna pełna – obliczenia sprawdzające

Dane: tynk c-w 1,5 cm | gazobeton 600, 36 cm | tynk c-w 1,5 cm | wełna mineralna 3 cm | tynk c-w 1,0 cm
θi = +20 °C, φi = 60 %; θe = −20 °C, φe = 85 %; Rsi = 0,13, Rse = 0,04 m²K/W (strumień poziomy)

## 1. Opory cieplne R = d/λ
| warstwa | d [m] | λ | R [m²K/W] | ΣR | θ na granicy [°C] |
|---|---|---|---|---|---|
| Rsi | – | – | 0,130 | 0,130 | θsi = **18,04** |
| tynk c-w | 0,015 | 0,82 | 0,0183 | 0,148 | **17,76** |
| gazobeton | 0,36 | 0,21 | 1,7143 | 1,863 | **−8,14** |
| tynk c-w | 0,015 | 0,82 | 0,0183 | 1,881 | **−8,42** |
| wełna | 0,03 | 0,042 | 0,7143 | 2,595 | **−19,21** |
| tynk c-w | 0,01 | 0,82 | 0,0122 | 2,607 | **−19,40** |
| Rse | – | – | 0,040 | 2,647 | −20,00 |

RT = 2,647 ≈ 2,65 m²K/W  U = 1/RT = 0,378 ≈ **0,38 W/(m²K)**, ΔU = 0 (ściana pełna) → Uc = 0,38

## 2. Temperatury
q = (θi − θe)/RT = 40/2,647 = 15,11 W/m²; θn = θi − q·ΣRn
np. θsi = 20 − 15,11·0,13 = 18,04 °C; θ2 = 20 − 15,11·1,863 = −8,14 °C

## 3. Warunek U ≤ Umax
0,38 > 0,20 → **niespełniony**. Wymagane RT ≥ 1/0,20 = 5,0
Δd = (5,0 − 2,647)·0,042 = 0,099 ≈ **0,10 m** → wełna 3 + 10 = 13 cm: RT = 5,03, U = 0,199 ≤ 0,20 ✓

## 4. Głębokość strefy przemarzania (0 °C w gazobetonie)
x0 = 0,36·17,76/(17,76 + 8,14) = 0,247 m od wewn. lica gazobetonu (0,262 m od wewn. lica ściany)
od zewnątrz: 0,430 − 0,262 = **0,168 ≈ 0,17 m**

## 5. Temperatura minimalna / kondensacja powierzchniowa
ps(20 °C) = 23,40 hPa → pi = 0,60·23,40 = 14,04 hPa → temperatura punktu rosy θs ≈ 12,0 °C (tabl. NA.3: 14,03 hPa przy 12,0 °C)
θsi = 18,04 °C > 12,0 °C → brak kondensacji powierzchniowej.
fRsi = (18,04 + 20)/40 = 0,951 > 0,72 (WT 2021) → brak ryzyka pleśni ✓

## 6. Kondensacja międzywarstwowa (Glaser)
μ: tynk 25, gazobeton 7, wełna 1,3 → sd = μ·d: 0,375 | 2,520 | 0,375 | 0,039 | 0,250; Σsd = 3,559 m
pe = 0,85·1,03 = 0,876 hPa
| granica | sd | θ | p (prosta) | ps |
|---|---|---|---|---|
| tynk/gazobeton | 0,375 | 17,76 | 12,65 | 20,32 |
| gazobeton/tynk | 2,895 | −8,14 | 3,33 | 3,06 ⚠ |
| tynk/wełna | 3,270 | −8,42 | 1,94 | 2,98 |
| wełna/tynk zewn. | 3,309 | −19,21 | 1,80 | 1,11 ⚠ |
| zewn. | 3,559 | −19,40 | 0,88 | 1,09 |

p > ps → **wystąpi kondensacja**. Z konstrukcji stycznych: płaszczyzna kondensacji na styku wełna | tynk zewn.
Natężenie (δ0 = 2·10⁻¹⁰ kg/(m·s·Pa)): gc = δ0·[(1404−111)/3,309 − (111−88)/0,250] ≈ 5,9·10⁻⁸ kg/(m²s) ≈ 5 g/(m²·doba) w warunkach obliczeniowych (−20 °C).
