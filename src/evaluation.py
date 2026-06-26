import numpy as np

def metrics(y_true, y_pred):
    tp = ((y_true==1)&(y_pred==1)).sum()
    fp = ((y_true==0)&(y_pred==1)).sum()
    fn = ((y_true==1)&(y_pred==0)).sum()

    p = tp/(tp+fp+1e-6)
    r = tp/(tp+fn+1e-6)
    f1 = 2*p*r/(p+r+1e-6)
    return p,r,f1