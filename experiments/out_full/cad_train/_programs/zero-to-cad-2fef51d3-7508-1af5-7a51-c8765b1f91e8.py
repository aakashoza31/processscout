import sand3d as s3d

L = 80.0
H = 60.0
W_HALF = 30.0
T = 5.0
C = 0.8

profile = s3d.poly([(0, C), (C, 0), (W_HALF - C, 0), (W_HALF, C), (W_HALF, T - C), (W_HALF - C, T), (T + C, T), (T, T + C), (T, H - T - C), (T + C, H - T), (W_HALF - C, H - T), (W_HALF, H - T + C), (W_HALF, H - C), (W_HALF - C, H), (C, H), (0, H - C)])
part = s3d.at(s3d.extrude("ParametricChamferedProfile", profile, L), x=-W_HALF / 2, y=-H / 2)