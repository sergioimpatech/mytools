import mytools as mt
print('PI_INT:', mt.PI_INT)
print('E_INT:', mt.E_INT)
n = int(input("Quantas casas decimais de π? "))
print("3," + mt.pi_real(n))
k = int(input("Quantas casas decimais de e? "))
print("2," + mt.e_real(k))