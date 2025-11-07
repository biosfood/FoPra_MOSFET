from common import *

globals().update((name, value) for name, value in doRead("3.1").items())

angle_uncert = 0.028

psi = Measurement(135.1, angle_uncert) * u.deg
phi = Measurement(10.9, angle_uncert) * u.deg
rel = Measurement(61.59, angle_uncert) * u.deg

psi = (psi - rel) / 2
phi = (rel - phi) / 2

print(f"psi = {psi.to(u.deg):.2ufLx}, phi = {phi.to(u.deg):.2ufLx}")
epsilon = phi + psi
print(f"\\epsilon = {epsilon.to(u.deg):.2ufLx}")


delta = phi2-phi1

fig, ax = plt.subplots()

def model(la, n0, n):
    return n0 + la * n


n = np.array([umath.sin(((d + epsilon).to(u.dimensionless)/2).magnitude) / umath.sin(epsilon.to(u.dimensionless).magnitude / 2)* u.dimensionless for d in delta]) 
n = np.array([Measurement(n.magnitude.nominal_value, n.magnitude.std_dev) for n in n])
n0, kappa = fit(model, la, n, [1.65 * u.dimensionless, -0.01 / 200 / u.nm], ax)
errorbar(ax, la, n)

plt.xlabel("$\\lambda$ in $\\SI{}{\\nano\\meter}$")
plt.ylabel("$n$")

ax.legend([
    f"$n = n_0 + \\lambda \\kappa$,\n$n_0 = {n0:.2ufLx}, \\kappa = {kappa.to(1 / u.um):.2ufLx}$",
    "gemessene Daten"
], loc="upper right")

fig.savefig("files/3.pdf")


globals().update((name, value) for name, value in doRead("3.2").items())

delta = phi2-phi1
n = np.array([umath.sin(((d + epsilon).to(u.dimensionless)/2).magnitude) / umath.sin(epsilon.to(u.dimensionless).magnitude / 2)* u.dimensionless for d in delta]) 
n = np.array([Measurement(n.magnitude.nominal_value, n.magnitude.std_dev) for n in n])
for name, n in zip(name, n):
    la = (n-n0) / kappa
    print(f"{name} & {la.to(u.um):.2ufLx} \\\\")