import sand3d as s3d
L = 100.0
H = 80.0
F = 30.0
T = 5.0
FT = 10.0
profile = s3d.poly([(0, 0), (F, 0), (F, FT), (T, FT), (T, H - FT), (F, H - FT), (F, H), (0, H)])
part = s3d.extrude("ExtrudedProfile", profile, L, on=s3d.Frame((0, -L / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.at(part, x=-F / 2)