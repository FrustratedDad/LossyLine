import numpy as np
import src.config as config

def realpart(b,f):
    return np.exp(-config.alpha*config.load_distance/100)*np.cos(2*np.pi*f-b*config.load_distance/100)