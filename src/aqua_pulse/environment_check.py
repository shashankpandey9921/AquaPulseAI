import sys
import pandas as pd
import numpy as np
import sklearn
import streamlit as st

print("AquaPulse AI Environment Check")
print("------------------------------")
print("Python version:", sys.version)
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
print("Scikit-learn version:", sklearn.__version__)
print("Streamlit version:", st.__version__)

print("\nEnvironment is ready!")