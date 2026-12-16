import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ti, te, phi_i, phi_e = 20.0, -20.0, 0.60, 0.85
Rsi, Rse = 0.13, 0.04
# nazwa, d [m], lambda, mu
L = [("tynk c-w", 0.015, 0.82, 25), ("gazobeton 600", 0.36, 0.21, 7.0),
     ("tynk c-w", 0.015, 0.82, 25), ("wełna min.", 0.03, 0.042, 1.3),
     ("tynk c-w", 0.01, 0.82, 25)]

def ps(t):  # cisnienie nasycenia [hPa] (Magnus, zgodne z tablica NA.3)
    t = np.asarray(t, float)
    return np.where(t >= 0, 6.105*np.exp(17.269*t/(237.3+t)), 6.105*np.exp(21.875*t/(265.5+t)))

R = [d/l for _, d, l, _ in L]
RT = Rsi + sum(R) + Rse
q = (ti-te)/RT
print(f"R warstw: {[round(r,4) for r in R]}  RT={RT:.4f}  U={1/RT:.4f}  q={q:.3f} W/m2")
cum = np.cumsum([Rsi]+R+[Rse])
th = ti - q*cum
for c, t in zip(cum, th): print(f"  sumR={c:.4f}  theta={t:.2f}")
# granice geometryczne
x = np.concatenate([[0], np.cumsum([d for _, d, _, _ in L])])
D = x[-1]
thx = th[:-1]  # theta_si, theta po kazdej warstwie (ostatnia = theta_se)
# 0 st C w gazobetonie
x0 = x[1] + L[1][1]*thx[1]/(thx[1]-thx[2])
print(f"0C w odl. {x0:.4f} m od wew., strefa przemarzania od zewn. = {D-x0:.4f} m")
# docieplenie
dd = (1/0.20 - RT)*0.042
print(f"dd={dd:.4f} m; z 10 cm: U={1/(RT+0.10/0.042):.4f}")
pi_, pe = phi_i*ps(ti), phi_e*ps(te)
tdew = 237.3*np.log(pi_/6.105)/(17.269-np.log(pi_/6.105))
print(f"psi={ps(ti):.2f} pi={pi_:.2f} pse={ps(te):.3f} pe={pe:.3f} t_rosy={tdew:.2f} fRsi={(th[0]-te)/(ti-te):.3f}")
sd = [d*m for _, d, _, m in L]; sdc = np.concatenate([[0], np.cumsum(sd)]); SD = sdc[-1]
print(f"sd={sd} SD={SD:.3f}")
# siatka punktów
xs, ts, ss = [], [], []
for k, (n, d, l, m) in enumerate(L):
    f = np.linspace(0, 1, 201)
    xs += list(x[k]+f*d); ts += list(thx[k]+f*(thx[k+1]-thx[k])); ss += list(sdc[k]+f*sd[k])
xs, ts, ss = map(np.array, (xs, ts, ss))
p = pi_ - (pi_-pe)*ss/SD; PS = ps(ts)
for k in range(len(x)):
    i = min(k*201, len(xs)-1) if k < len(L) else len(xs)-1
    print(f"  granica x={x[k]:.3f} sd={sdc[k]:.3f} t={thx[k]:.2f} p={pi_-(pi_-pe)*sdc[k]/SD:.2f} ps={float(ps(thx[k])):.2f}")
bad = xs[p > PS]
if bad.size: print(f"KONDENSACJA: p>ps dla x={bad.min():.3f}..{bad.max():.3f} m")
# Glaser - styczne (otoczka wypukla dolna ps(sd))
pts = sorted(zip(ss, PS)); pts = [(0, pi_)] + pts + [(SD, pe)]
hull = []
for P in pts:
    while len(hull) >= 2 and (hull[-1][0]-hull[-2][0])*(P[1]-hull[-2][1]) - (hull[-1][1]-hull[-2][1])*(P[0]-hull[-2][0]) <= 0:
        hull.pop()
    hull.append(P)
touch = [h for h in hull[1:-1]]
if touch:
    s1, p1 = touch[0]; s2, p2 = touch[-1]
    delta0 = 2.0e-10  # kg/(m s Pa)
    g = delta0*((pi_-p1)*100/s1 - (p2-pe)*100/(SD-s2))
    print(f"Glaser: strefa sd {s1:.3f}..{s2:.3f}; gc={g:.3e} kg/(m2 s) = {g*3600*24*1000:.2f} g/(m2 doba)")
    xz = np.interp([s1, s2], ss, xs); print(f"strefa kondensacji x={xz[0]:.3f}..{xz[1]:.3f} m od wew.")

# ===== WYKRES 1: rozkład temperatur (skala geometryczna) =====
cols = ["#d9d9d9", "#f2e2b8", "#d9d9d9", "#f7c6d0", "#d9d9d9"]
fig, ax = plt.subplots(figsize=(8.27, 11.69))
for k, (n, d, l, m) in enumerate(L):
    ax.axvspan(x[k]*100, x[k+1]*100, color=cols[k], alpha=.8, lw=0)
    if d > 0.02: ax.text((x[k]+d/2)*100, 21.5, f"{n}\n{d*100:g} cm\nλ={l}", ha="center", va="bottom", fontsize=8)
ax.axvspan((x0)*100, D*100, ymin=0, ymax=1, facecolor="none", hatch="///", edgecolor="#2b6cb0", lw=0)
xin, xout = -6, D*100+6
ax.plot([xin, 0], [ti, ti], "r--", lw=1); ax.plot([D*100, xout], [te, te], "b--", lw=1)
ax.plot([xin*0.5, 0], [ti, th[0]], "r:", lw=1)
ax.plot([D*100, xout*0+D*100+3], [thx[-1], te], "b:", lw=1)
ax.plot(x*100, thx, "k-o", lw=2, ms=4)
offs = [(-48, -14), (8, 6), (-52, -4), (8, -14), (-55, -4), (8, 6)]
for (xx, tt), o in zip(zip(x*100, thx), offs):
    ax.annotate(f"{tt:.2f}°C", (xx, tt), textcoords="offset points", xytext=o, fontsize=8,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=.85))
ax.axhline(0, color="#2b6cb0", lw=1)
ax.annotate("", xy=(x0*100, -23), xytext=(D*100, -23), arrowprops=dict(arrowstyle="<->", color="#2b6cb0"))
ax.text((x0+D)/2*100, -24.8, f"strefa przemarzania ≈ {(D-x0)*100:.1f} cm", ha="center", color="#2b6cb0", fontsize=9, weight="bold", bbox=dict(fc="white", ec="#2b6cb0"))
ax.plot([x0*100], [0], "o", color="#2b6cb0"); ax.annotate(f"0°C  (x = {x0*100:.1f} cm od wewn.)", (x0*100, 0), xytext=(-150, 10), textcoords="offset points", color="#2b6cb0", fontsize=8)
ax.text(xin+0.3, ti+0.4, f"ti = +{ti:g}°C", color="r", fontsize=8); ax.text(D*100+0.5, te-1.2, f"te = {te:g}°C", color="b", fontsize=8)
ax.set_xlim(xin, xout); ax.set_ylim(-26, 27)
ax.set_xlabel("grubość przegrody x [cm] (od strony wewnętrznej)"); ax.set_ylabel("temperatura θ [°C]")
ax.set_xticks(np.arange(0, 45, 2.5)); ax.set_yticks(np.arange(-25, 26, 5)); ax.grid(alpha=.3)
ax.set_title(f"Rozkład temperatury w ścianie\nRT = {RT:.3f} m²K/W,  U = {1/RT:.3f} W/(m²K),  q = {q:.2f} W/m²", fontsize=11)
fig.tight_layout(); fig.savefig("wykres_temperatura.png", dpi=200)

# ===== WYKRES 2: Glaser (skala sd) =====
fig, ax = plt.subplots(figsize=(11.69, 8.27))
for k in range(len(L)):
    ax.axvspan(sdc[k], sdc[k+1], color=cols[k], alpha=.8, lw=0)
    ax.text((sdc[k]+sdc[k+1])/2, 24 - 2.2*(k >= 3)*(k-2), f"{L[k][0]}\nsd={sd[k]:.3f} m", ha="center", fontsize=7,
            bbox=dict(fc="white", ec="none", alpha=.8))
ax.plot(ss, PS, "r-", lw=2, label="ps – ciśnienie nasycenia")
ax.plot([0, SD], [pi_, pe], "b--", lw=1.5, label="p – prosta ciśnienia cząstkowego (bez kondensacji)")
if touch:
    hx, hy = zip(*hull); ax.plot(hx, hy, "g-", lw=1.5, label="przebieg rzeczywisty (styczne – Glaser)")
    ax.axvline(s1, color="#2b6cb0", lw=2.5, label="płaszczyzna kondensacji (wełna | tynk zewn.)")
    ax.plot([s1], [p1], "o", color="#2b6cb0")
ax.set_xlabel("opór dyfuzyjny sd = Σ μ·d [m]"); ax.set_ylabel("ciśnienie pary [hPa]")
ax.set_ylim(0, 27); ax.grid(alpha=.3); ax.legend(loc="center right", fontsize=8)
ax.set_title(f"Wykres Glasera  (pi = {pi_:.2f} hPa, pe = {pe:.2f} hPa)")
fig.tight_layout(); fig.savefig("wykres_glaser.png", dpi=200)
