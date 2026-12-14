import sand3d as s3d

X_INNER = -3.61
X_LEFT = -5.11
X_RIGHT = 18.89
Y_BOTTOM = 0
Y_SHOULDER = 4.6
Y_TOP = 6.1
DEPTH = 30

profile = s3d.poly([(X_INNER, Y_BOTTOM), (X_LEFT, Y_BOTTOM), (X_LEFT, Y_TOP), (X_RIGHT, Y_TOP), (X_RIGHT, Y_SHOULDER), (X_INNER, Y_SHOULDER)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)