import numpy as np
s='Hello World'
a=np.frombuffer(s,dtype='sl')
print(a)
