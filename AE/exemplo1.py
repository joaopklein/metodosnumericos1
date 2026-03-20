import numpy as np
import math
import matplotlib.pyplot as plt

# dados iniciais
x = 1
n = 6
u = math.exp(1)

# série de MACLaurian
def ex(x,n):
    return x**n/math.factorial(n)

#pre alocação
soma = 0
estimativa = []
contador = []
EPT = []
EPEST = [100]
v_old = 0

#iterações
for i in range(n):
    
    soma = soma + ex(x,i)
    
    ept = abs((u - soma)/u)*100
    
    if i > 0:
        epest = abs((soma - v_old)/soma)*100
        EPEST.append(epest)
        
        #atualização
    v_old = soma
        
    
    EPT.append(ept)
    estimativa.append(soma)
    contador.append(i)

plt.figure()
plt.plot(contador,estimativa,'or', label="$e**x$")
plt.legend()
plt.xlabel("iteração")
plt.ylabel('esimativa')
plt.grid()

plt.figure()
plt.plot(contador,EPT,'ok',label="$E_{pt}$")
plt.plot(contador,EPEST,'og',label="$E_{pest}$")
plt.legend()
plt.xlabel("numero de termos")
plt.ylabel("$E_{pt}$ ou $E_{pest}$ (%)")
plt.grid() 
plt.show()     