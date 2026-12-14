import sand3d as s3d

DEPTH = 100
# Sketch vertices in perimeter order, coordinates in millimetres rounded to 0.01.
A = (-40.74, -23.67)
B = (-27.25, 19.94)
C = (-10.19, -10.76)
D = (-9.54, -11.03)
E = (7.17, 19.94)
F = (8.32, 19.08)
G = (20.94, -25.96)
H = (20.94, -27.11)
I = (12.62, -34.28)
J = (7.17, -10.76)
K = (3.70, -12.85)
L = (-7.75, -25.96)
M = (-10.19, -29.11)
N = (-11.19, -29.12)
O = (-24.39, -10.76)
P = (-34.71, -34.00)

s3d.at(s3d.extrude("Extruded sketch", s3d.poly([A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P]), DEPTH), x=9.90, y=7.17)
