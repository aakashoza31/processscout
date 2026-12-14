import sand3d as s3d

X_INNER = -5.34
X_OUTER = -45.16
Y_TOP = 41.94
Y_BOTTOM = -18.1
OFFSET = 25.4
DEPTH = 71.47

profile = [(0, 0), (X_INNER, Y_TOP), (X_OUTER, Y_TOP), (X_OUTER, Y_BOTTOM)]
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=False)
s3d.at(part, x=22.58, y=-11.92, z=OFFSET)