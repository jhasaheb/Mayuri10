import numpy as np
list=np.arange(5)
it=iter(list)
x=np.fromiter(it,dtype=float)
print(x)
