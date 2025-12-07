from common import *

globals().update((name, value) for name, value in doRead("cal").items())

U0 = Measurement(200, 0.01, u.mV)
F = np.array(list({f.value: Measurement(f.value, f.value * 0.02) for f in f}.values()))
f = np.array([Measurement(f.value, f.value * 0.02) for f in f])

U = np.array([Measurement(U.value, 0.001 * u.mV / np.sqrt(12)) for U in U])

def model(C, C0, U0):
    return U0 * C/(C+C0)

C0_data = {}
U0_data = {}

fig, ax = plt.subplots()
# C0, U0 = fit(model, C, U, [1*u.nF, 1*u.volt], ax)
for current_F in F:
    mask = np.array([f.value == current_F.value for f in f], dtype=np.bool)
    C0, U0 = fit(model, C[mask], U[mask], [1*u.nF, 1*u.volt], ax)
    errorbar(ax, C[mask], U[mask])
    C0_data[current_F] = C0
    U0_data[current_F] = U0
    print(f"C_0 = {C0:.2ufLx}")
    print(f"U_0 = {U0.to(u.mV):.2ufLx}")
ax.set(ylabel="$U$ in $\\SI{}{\\milli\\volt}$")
ax.set(xlabel="$C$ in $\\SI{}{\\nano\\farad}$")
ax.legend([
    *[f"$U = U_0 \\frac{{C}}{{C+C_0}}$, $C_0 = {C0:.2ufLx}$, $U_0 = {U0.to(u.mV):.2ufLx}$" for C0, U0 in zip(C0_data.values(),U0_data.values())],
    *[f"gemessene Daten für $f = {F:.2ufLx}$" for F in F],
], loc="upper left")


for f, C0, U0 in zip(C0_data.keys(), C0_data.values(),U0_data.values()):
    print(f"$f = {f:.2ufLx}$:\n$U = U_0 \\frac{{C}}{{C+C_0}}$, $C_0 = {C0:.2ufLx}$, $U_0 = {U0.to(u.mV):.2ufLx}$") 

fig.savefig("files/cal.pdf")
