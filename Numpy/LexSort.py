import numpy as np
nm={"raju","anil","ravi","amar"}
dv={"F.Y.","S.Y.","S.Y.","F.Y."}
ind=np.lexsort((dv,nm))
print("Applying lexsort() function: ")
print(ind)
print()
print("use this index to get sorted data")
print([nm[i]+", "+dv[i] for i in ind])
