from common import *

globals().update((name, value) for name, value in doRead("1").items())

fig, ax = plt.subplots()

d1 /= 2
d2 /= 2
d3 /= 2

def model(n, a):
    return n*a

a1, = fit(model, n[:-1], d1[:-1], [1*u.mm], ax)
errorbar(ax, n[:-1], d1[:-1])

a2, = fit(model, n[:-3], d2[:-3], [1*u.mm], ax)
errorbar(ax, n[:-3], d2[:-3])

a3, = fit(model, n[:], d3[:], [1*u.mm], ax)
errorbar(ax, n[:], d3[:])

l = np.array([
    Measurement(195.0, 1) * u.cm,
    Measurement(115.0, 1) * u.cm,
    Measurement(157.0, 1) * u.cm,
])
print(f"{umath.atan((d1[-2]/(2*l[0])).to(u.dimensionless).magnitude)}")

ax.legend([
    f"$a = n a_1, a_1 = {a1:.2ufLx}$",
    f"$a = n a_2, a_2 = {a2:.2ufLx}$",
    f"$a = n a_3, a_3 = {a3:.2ufLx}$",
    f"gemessene Daten für $l_1 = {l[0]:.2ufLx}$",
    f"gemessene Daten für $l_2 = {l[1]:.2ufLx}$",
    f"gemessene Daten für $l_3 = {l[2]:.2ufLx}$",
], loc="upper left").set_zorder(-5)

ax.set(xlabel="$n$")
ax.set(ylabel="$a$ in $\\SI{}{\\milli\\meter}$")
print(f"a_1 = {a1:.2ufLx}")
print(f"a_2 = {a2:.2ufLx}")
print(f"a_3 = {a3:.2ufLx}")

fig.savefig("files/1.1.pdf")

a = np.array([a1,a2,a3])

fig, ax = plt.subplots()

def model(l, l0, d):
    return (l-l0)*d

l0, m = fit(model, l, a, [100 * u.cm, 1 * u.dimensionless], ax)
errorbar(ax, l, a)

ax.set(xlabel="$l$ in $\\SI{}{\\centi\\meter}$", ylabel="Abstand $d$ in $\\SI{}{\\centi\\meter}$")

ax.legend([
    f"$d = (l-l_0)m$\n$l_0 = {l0:.2ufLx}, m = {m:.2ufLx}$",
    "Gemessene Daten",
], loc="upper left")

fig.savefig("files/1.2.pdf")

print(f"d = \\frac{{\\lambda}}{{m}} = {(Measurement(532, 1) * u.nm / m).to(u.um):.2ufLx}")
