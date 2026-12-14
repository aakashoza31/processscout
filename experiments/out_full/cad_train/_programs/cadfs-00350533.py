import sand3d as s3d

X_LEFT = -49.06
Y_INNER = 26.32
Y_TOP = 31.55
EXTRUSION_DEPTH = 40.132

profile = [(0.0, 0.0), (X_LEFT, 0.0), (X_LEFT, Y_TOP), (0.0, Y_INNER)]
part = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)
s3d.at(part, x=X_LEFT / 2, y=0, z=0, anchor="bottom")