import numpy as np
import src.config as config

def imagpart(b,f):
    return np.exp(-config.alpha*config.load_distance/100)*np.sin(2*np.pi*f-b*config.load_distance/100)