import sand3d as s3d

X_END = 1200
Y_START = -1000
X_INNER = 1137.7
Y_INNER = -948.09
EXTRUSION_DEPTH = 40

profile = [(-X_END / 2, Y_START), (X_END / 2, 0), (X_INNER - X_END / 2, 0), (-X_END / 2, Y_INNER)]
part = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)