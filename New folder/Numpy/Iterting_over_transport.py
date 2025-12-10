import numpy as np
a=np.arange(0,60,5)
a=a.reshape(3,4)
print(a)
b=a.T
print(b)
for x in np.nditer(b):
    print(x)
