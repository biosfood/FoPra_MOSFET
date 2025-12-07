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
C_min = None

for light in ["light", "nolight"]:
    fig, ax = plt.subplots()
    for f in F:
        U0 = U0_data[f]
        C0 = C0_data[f]
        globals().update((name, value) for name, value in doRead(f"MOS_{f}_{light}").items())
        U = np.array([Measurement(U.value, 0.001 * u.mV / np.sqrt(12)) for U in U])
        C = [C0 / (U0 / U - 1) for U in U]
        if f == "640" and light == "light":
            C_min = min(C)
        C_start.append(C[0])
        def model(U, V_th, C0, a, b, c, d):
            #print(U, V_th, C0, a, b, c, d)
            s = 1/(1+np.exp(a * (U - V_th)))
            return b + c * s + d * s * U
        V_fb, *_ = fit(model, V_G, C, [1*u.V, 1*u.nF, 1/u.V, 1*u.nF, 1*u.nF, 1*u.nF/u.V])
        print(f"{light}: {f}, V_fb = {V_fb:.2ufLx}")
        search_C = min(C)
        mask = np.array([C.value == search_C.value for C in C], dtype=np.bool)
        V_th = V_G[mask][0]
        print(f"{light}: {f}, V_th = {V_th:.2ufLx}\n\n")

        ax.plot([],[])
        plot(ax, [V_G/ (1*u.V) for V_G in V_G], [C/ (1 * u.nF) for C in C], label=f"$f = {Measurement(float(f), float(f) * 0.02, u.hertz):.2ufLx}$")
    plt.legend()
    ax.set(xlabel="$U_G$ in $\\SI{}{\\volt}$")
    ax.set(ylabel="$C$ in $\\SI{}{\\nano\\farad}$")
    fig.savefig(f"files/MOS_{light}.pdf")

C_ox = average(C_start)
print(f"$C_{{ox}} = {C_ox:.2ufLx}")
print(f"$d = {(3.9 * u.epsilon_0 * np.pi * (2.5 * u.mm)**2 / C_ox).to(u.nm):.2ufLx}$")
print(f"C_min = {C_min:.2ufLx}")
print(f"C_min/C_ox = {C_min/C_ox:.2ufLx}")


print(f"Q = {(C_ox*(0.75 * u.V + Measurement(2.163, 0.016, u.V))).to(u.nC):.2ufLx}")
print(f"N = {(C_ox*(0.75 * u.V + Measurement(2.163, 0.016, u.V))/(u.e * np.pi * (2.5 * u.mm)**2 )).to(1/u.cm**2):.2uLx}")
