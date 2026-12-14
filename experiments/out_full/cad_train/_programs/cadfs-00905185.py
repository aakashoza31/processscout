import sand3d as s3d

X0 = 75.0
Y0 = -75.15
X1 = 33.93
Y1 = 12.27
X2 = 0
Y2 = -32.64
X3 = 29.58
OFFSET_DISTANCE = 25.4
DEPTH = 66.93

PROFILE = [(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y2)]
PART = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), DEPTH)
s3d.at(PART, x=0, y=0, z=0)
