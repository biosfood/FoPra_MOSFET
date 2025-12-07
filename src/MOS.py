from common import *

U0_data = {
    "64": Measurement(12.50, 0.94, u.mV),
    "640": Measurement(12.73, 0.98, u.mV),
    "6400": Measurement(10.50, 0.66, u.mV),
}
C0_data = {
    "64": Measurement(24.6, 2.5, u.nF),
    "640": Measurement(25.6, 2.6, u.nF),
    "6400": Measurement(21.0, 1.9, u.nF),
}

F = ["64", "640", "6400"]
C_start = []

for light in ["light", "nolight"]:
    fig, ax = plt.subplots()
    for f in F:
        U0 = U0_data[f]
        C0 = C0_data[f]
        globals().update((name, value) for name, value in doRead(f"MOS_{f}_{light}").items())
        C = [C0 / (U0 / U - 1) for U in U]
        C_start.append(C[0])
        ax.plot([],[])
        plot(ax, [V_G/ (1*u.V) for V_G in V_G], [C/ (1 * u.nF) for C in C], label=f"$f = {Measurement(float(f), float(f) * 0.02, u.hertz):.2ufLx}$")
    plt.legend()
    ax.set(xlabel="$V_G$ in $\\SI{}{\\volt}$")
    ax.set(ylabel="$C$ in $\\SI{}{\\nano\\farad}$")
    fig.savefig(f"files/MOS_{light}.pdf")

C_ox = average(C_start)
print(f"$C_{{ox}} = {C_ox:.2ufLx}")
print(f"$d = {(3.9 * u.epsilon_0 * np.pi * (5 * u.mm)**2 / C_ox).to(u.nm):.2ufLx}$")