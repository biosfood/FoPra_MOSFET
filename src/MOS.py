from common import *

U0 = Measurement(12.5, 1.3 / 10, u.mV)
C0 = Measurement(25, 4/ 10, u.nF)

for light in ["light", "nolight"]:
    fig, ax = plt.subplots()
    for f in ["64", "640", "6400"]:
        globals().update((name, value) for name, value in doRead(f"MOS_{f}_{light}").items())
        C = [C0 / (U0 / U - 1) for U in U]
        errorbar(ax, V_G, C)
    ax.set(xlabel="$V_G$ in $\\SI{}{\\volt}$")
    ax.set(ylabel="$C$ in $\\SI{}{\\nano\\farad}$")
    fig.savefig(f"files/MOS_{light}.pdf")