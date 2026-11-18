# Exemple 11 — La courbe du coût, en barres
# Sortie attendue :
# 0 #################################### 9.0
# 1 ####################### 5.76
# 2 ############## 3.69
# 3 ######### 2.36
# 4 ###### 1.51
# 5 ### 0.97
# 6 ## 0.62
# 7 # 0.4

def cout(w):
    return (w - 3) ** 2

def gradient(w):
    return 2 * (w - 3)

w = 0.0
pas = 0.1
for i in range(8):
    c = cout(w)
    print(i, "#" * int(c * 4), round(c, 2))
    w = w - pas * gradient(w)
