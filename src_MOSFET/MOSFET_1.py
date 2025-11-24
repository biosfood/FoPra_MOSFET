import Analysistools as an
import numpy as np
import matplotlib.pyplot as plt

def calculating_maximum(data):
    maximum = [0, 0]
    for row in data:
        if row[1] > maximum[1]:
            maximum = [row[0], row[1]]
    return maximum

print("-------Auswertung MOSFET 1-------")
data = an.read_csv_file("data/MOSFET_1_corrected.csv")

data = [sets for sets in data if sets[0] >0] # Remove rows with V_G <= 0
data = np.array(data)

print("-----Plott dI_SD/dV_G-----")
plt.plot(data[:,0], data[:,1])
plt.xlabel("$V_G$ in $\\mathrm{V}$")
plt.ylabel("$\\frac{dI_{SD}}{dV_G}$ in $\\mathrm{mA/V}$")
plt.grid()
plt.savefig("../files/MOSFET_1_dI_SD_dV_G.pdf")
plt.show()

print("-----Numerical integration of dI_SD/dV_G-----")
I_SD = np.zeros(len(data[:,0]))
for i in range(1, len(data[:,0])):
    I_SD[i] = I_SD[i-1] + 0.5 * (data[i,1] + data[i-1,1]) * (data[i,0] - data[i-1,0])

plt.plot(data[:,0], I_SD)
plt.xlabel("$V_G$ in $\\mathrm{V}$")
plt.ylabel("$I_{SD}$ in $\\mathrm{mA}$")
plt.grid()
plt.savefig("../files/MOSFET_1_I_SD.pdf")
plt.show()

maximum = calculating_maximum(data)
V_T = maximum[0]
print(f"Threshold voltage is {V_T}V for temperature 300K")

print("----Calculating mhu_eff----")
L = 1
W = 1
e = 1
C_ox = 1
V_D = 0.1

data_ns = []
dI_SD = []
for row in data:
    ns_temp = C_ox/(L*W*e)*(row[0]-V_T)
    if ns_temp > 0:
        data_ns.append(ns_temp)
        dI_SD.append(row[1])
data_ns = np.array(data_ns)

data_mhu = []
for i in range(1, len(data_ns)):
    data_mhu.append(L/(W*e)*I_SD[i-1]/V_D*1/data_ns[i])
data_mhu = np.array(data_mhu)


print("----Calculating mu_FE-----")
mu_FE = []
for i in range(len(data_mhu)-1):
    mu_FE_temp = data_mhu[i]+ data_ns[i+1]* (data_mhu[i+1]-data_mhu[i])/ (data_ns[i+2]-data_ns[i+1]) #Nummerische Ableitung
    mu_FE.append(mu_FE_temp)
mu_FE = np.array(mu_FE)

print("------Plot mu_FE-----")
plt.plot(data_ns[1:-1], mu_FE, label="$\\mu_{FE}$")
plt.plot(data_ns[1:-1], data_mhu[:-1], label="$\\mu_{eff}$")
plt.legend()
plt.ylabel("$\\mu in \\frac{L^2}{C_{ox}} \\frac{1}{k \\cdot \\Omega \\cdot e_0}$")
plt.xlabel("$n_s$ in $\\frac{C_{ox}}{L*W*e}~eV$")
plt.grid()
plt.savefig("../files/MOSFET_mu_1_together.pdf")
plt.show()

print("-------Getting the scattering time tau-------")
m_eff = 0.19 * 9.11e-31  # effective mass
mu_eff_max = max(data_mhu)
print(f"The maximum effective mobility mu_eff_max is {mu_eff_max} in units of L^2/(C_ox * k * Ohm * e0)")
tau = mu_eff_max * m_eff / e
print(f"The scattering time tau is {tau} s for temperature 300K")



