import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

#Henter ut dataen fra CSV filene
base = os.path.dirname(__file__)
wave_max = pd.read_csv(os.path.join(base, "wave_max2.csv"))
wave_min = pd.read_csv(os.path.join(base, "wave_min2.csv"))


#Funksjon som regner ut gjennomsnittet av toppunkter --- Kunstig intelegens brukt for å lage denne delen
def gjennomsnitt_av_topper(tid, signal, freq=1000):
    dt = tid.iloc[1] - tid.iloc[0]
    fs = 1 / dt
    min_distanse = int(fs / freq)

    peaks, _ = find_peaks(signal, distance=min_distanse)
    peak_values = signal.iloc[peaks]

    return peak_values.mean()


#Finner toppunker med funksjonen: gjennomsnitt_av_topper
max_max = gjennomsnitt_av_topper(wave_max["tid"], wave_max["volt"])
max_min = gjennomsnitt_av_topper(wave_min["tid"], wave_min["volt"])

#Regner ut makimum og minimumsverdier som desibel
min_db = np.log10(max_min) * 20
max_db = np.log10(max_max) * 20

#Printer resultatet til terminalen
print(f"Gjennomsnittlig topp (maks) er {round(max_max,3)} mV, som gir {max_db:.2f} dB")
print(f"Gjennomsnittlig topp (min)  er {round(max_min,3)} mV, som gir {min_db:.2f} dB")


plt.figure(figsize=(10,4))
plt.ylim(-.75,.75)
plt.plot(wave_max["tid"], wave_max["volt"], color="red", label="maks")
plt.plot(wave_min["tid"],  wave_min["volt"],  color="blue",   label="min")
plt.ylabel("Volt [mV]")
plt.xlabel("Tid [ms]")
plt.title("Plot: maks og min output av demperledd")
plt.grid()
plt.legend()
plt.show()
