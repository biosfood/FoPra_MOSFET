from common import *

U0 = Measurement(12.5, 1.3, u.mV)
C0 = Measurement(25.3, 3.6, u.nF)

F = ["64", "640", "6400"]

for light in ["light", "nolight"]:
    fig, ax = plt.subplots()
    for f in F:
        globals().update((name, value) for name, value in doRead(f"MOS_{f}_{light}").items())
        C = [C0 / (U0 / U - 1) for U in U]
        plot(ax, [V_G/ (1*u.V) for V_G in V_G], [C/ (1 * u.nF) for C in C])
    plt.legend([
        "$f = \\SI{64}{\\hertz}$",
        "$f = \\SI{640}{\\hertz}$",
        "$f = \\SI{6400}{\\hertz}$",
        ])
    ax.set(xlabel="$V_G$ in $\\SI{}{\\volt}$")
    ax.set(ylabel="$C$ in $\\SI{}{\\nano\\farad}$")
    fig.savefig(f"files/MOS_{light}.pdf")