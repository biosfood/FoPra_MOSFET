from common import *

globals().update((name, value) for name, value in doRead("cal").items())

U0 = Measurement(200, 0.01, u.mV)

def model(C, C0, U0):
    return U0 * C/(C+C0)


fig, ax = plt.subplots()
errorbar(ax, C,U)
C0, U0 = fit(model, C, U, [1*u.nF, 1*u.volt], ax)
ax.set(ylabel="$U$ in $\\SI{}{\\milli\\volt}$")
ax.set(xlabel="$C$ in $\\SI{}{\\nano\\farad}$")
ax.legend([
    f"$U = U_0 \\frac{{C}}{{C+C_0}}$, $C_0 = {C0:.2ufLx}$, $U_0 = {U0.to(u.mV):.2ufLx}$",
    "gemessene Daten",
])
print(f"C_0 = {C0:.2ufLx}")
print(f"U_0 = {U0.to(u.mV):.2ufLx}")
fig.savefig("files/cal.pdf")
