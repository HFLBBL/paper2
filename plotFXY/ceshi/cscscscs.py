import sympy as sp

# 定义参数坐标
xi, eta = sp.symbols('xi eta')

# 定义形状函数
phi1 = 2*(1 - xi - eta)**2 - (1 - xi - eta)
phi2 = (2*xi - 1)*xi
phi3 = (2*eta - 1)*eta
phi4 = 4*(1 - xi - eta)*xi
phi5 = 4*xi*eta
phi6 = 4*(1 - xi - eta)*eta

phis = [phi1, phi2, phi3, phi4, phi5, phi6]

# 定义积分区域（标准三角形）
# 使用二重积分，积分限为 0 <= eta <= 1 - xi, 0 <= xi <= 1
K = sp.Matrix(6, 6, lambda i, j: sp.integrate(phis[i] * phis[j], (xi, 0, 1), (eta, 0, 1 - xi)))

# 打印结果
sp.pprint(K)