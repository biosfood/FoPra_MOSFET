from common import *

l = np.array([
    Measurement(35.5, 1) * u.cm,
    Measurement(64.7, 1) * u.cm,
    Measurement(48.0, 1) * u.cm,
])

l0 = Measurement(4.25, 2) * u.cm
l -= l0

def model(n, N0, a):
    return N0 + n*a

res = []
for i in range(1, 4):
    globals().update((name, value) for name, value in doRead(f"2.{i}").items())
    L = l[i-1] - l0
    print(f"{umath.atan((lb[-1]/(2*L)).to(u.dimensionless).magnitude)}")
    fig,ax = plt.subplots()
    results = []
    for s in [lb, lg, lo]:
        N = np.array([umath.sin(umath.atan((s/(2*L)).to(u.dimensionless).magnitude)) for s in s])
        n_ = n[np.array([N.nominal_value != 0 for N in N])]
        N = N[np.array([N.nominal_value != 0 for N in N])]
        N = np.array([Measurement(n.nominal_value, n.std_dev) for n in N])
        results.append(fit(model, n_, N, [1*u.dimensionless, 1*u.dimensionless], ax))
        errorbar(ax, n_, N)
    
    ax.legend([
        f"$N = N_0 + a_bn$\n$a_b = {results[0][1]:.2ufLx}, N_0 = {results[0][0]:.2ufLx}$",
        f"$N = N_0 + a_gn$\n$a_g = {results[1][1]:.2ufLx}, N_0 = {results[1][0]:.2ufLx}$",
        f"$N = N_0 + a_on$\n$a_o = {results[2][1]:.2ufLx}, N_0 = {results[2][0]:.2ufLx}$",
        "gemessene Daten der blauen Linie",
        "grüne Linie",
        "orangene Linie",
    ], loc="upper left").set_zorder(-5)
    ax.set(xlabel="Interferenzordnung $n$", ylabel="$\\sin(\\tan^{-1}(s / l))$", title=f"$l = {L:.2ufLx}$")
    fig.savefig(f"files/2.{i}.pdf")
    res.append(results)

for i in range(3):
    b = Measurement(10.00, 10.00 * 0.002) * u.um
    a = varianceWeightedMean(np.array([
        res[j][i][1] for j in range(3)
    ]))
    la = a * b
    print(f"\\lambda_{i} = {la.to(u.nm):.2ufLx}")