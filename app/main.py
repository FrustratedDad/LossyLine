
import numpy as np
from scipy.signal.windows import tukey
from scipy.signal import hilbert

from src.config import stop_freq
from src.get_positive_float import get_positive_float
from src.realpart import realpart
from src.imagpart import imagpart
import matplotlib.pyplot as plt
import src.config as config

# Prompt user for stop and step frequency
config.stop_freq = get_positive_float("Start frequency is 0Hz.  Enter stop frequency in GHz (e.g., 40.0): ")
config.step_freq = get_positive_float("Enter step frequency in GHz (e.g., 1.0): ")
freq_multiplier=64
freq = np.arange(-freq_multiplier*config.stop_freq-config.step_freq, freq_multiplier*config.stop_freq + config.step_freq, config.step_freq)

while config.step_freq > 0.5*config.stop_freq:
    print("⚠️ Step frequency must not exceed half of stop frequency.")
    step_freq = float(input("Please re-enter a valid step frequency (GHz): "))

config.line_impedance = get_positive_float("Enter a real line impedance in Ohms (e.g., 100): ")
config.load_impedance = get_positive_float("Enter a real load impedance in Ohms (e.g., 90): ")
config.load_distance = get_positive_float("Enter the distance between the line input and the load in cm (e.g., 10): ")

print("\nNow, we'll express the line loss per meter as k1*sqrt(freq)+k2*freq.")
config.k1 = get_positive_float("Enter k1 with units of loss in dB/m/sqrt(GHz) (e.g., 1.00): ")
config.k2 = get_positive_float("Enter k2 with units of loss in dB/m/GHz (e.g., 1.23): ")
loss = (config.k1 * np.sqrt(np.abs(freq)) + config.k2 * np.abs(freq)) * config.load_distance/100
config.alpha = -loss/(config.load_distance/100)/8.6859  #This is the real portion of the line's propagation constant in Nepers/m.
#config.alpha_windowed=tukey(config.alpha.size, alpha=1-1/freq_multiplier)*config.alpha
#config.beta=-2*np.pi*np.imag(hilbert(config.alpha_windowed))
#Econfig.velocity=2*np.pi*freq*1e9/config.beta
#c=3e8


freq_mask = (freq >= 0) & (freq <= config.stop_freq)  # boolean mask
plt.plot(freq[freq_mask], -loss[freq_mask], marker='o')  # Use markers to see points
plt.xlabel("Frequency (GHz)")
plt.ylabel("Loss (dB)")
plt.title("Loss vs Frequency")
plt.grid(True)
plt.show()

#freq_mask = (np.abs(freq) <= config.stop_freq)  # boolean mask
#plt.plot(freq[freq_mask], config.alpha[freq_mask], marker='o')  # Use markers to see points
#plt.xlabel("Frequency (GHz)")
#plt.ylabel("alpha (Np/m)")
#plt.title("alpha vs Frequency")
#plt.grid(True)
#plt.show()

#plt.plot(freq, config.alpha_windowed, marker='o')  # Use markers to see points
#plt.xlabel("Frequency (GHz)")
#plt.ylabel("alpha_windowed (Np/m)")
#plt.title("alpha_windowed vs Frequency")
#plt.grid(True)
#plt.show()

#freq_mask = (np.abs(freq) <= config.stop_freq)  # boolean mask
#plt.plot(freq[freq_mask], config.beta[freq_mask], marker='o')  # Use markers to see points
#plt.xlabel("Frequency (GHz)")
#plt.ylabel("beta (rad/m)")
#plt.title("beta vs Frequency")
#plt.grid(True)
#plt.show()

#freq_mask = (np.abs(freq) <= config.stop_freq)  # boolean mask
#plt.plot(freq[freq_mask], config.velocity[freq_mask]/c, marker='o')  # Use markers to see points
#plt.xlabel("Frequency (GHz)")
#plt.ylabel("velocity/c")
#plt.title("velocity/c vs frequency")
#plt.grid(True)
#plt.show()
