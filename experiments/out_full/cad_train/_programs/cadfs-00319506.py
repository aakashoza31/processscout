import sand3d as s3d

X_LEFT = -66.2
X_RIGHT = 35.4
X_INNER_LEFT = -40.8
X_INNER_RIGHT = 10.0
Y_BOTTOM = -42.07
Y_TOP = 34.13
Y_INNER_BOTTOM = -16.67
Y_INNER_TOP = 8.73
DEPTH = 25.4

profile = s3d.poly([(-50.8, -38.1), (50.8, -38.1), (50.8, 38.1), (25.4, 38.1), (25.4, -12.7), (-25.4, -12.7), (-25.4, 12.7), (-50.8, 12.7)])
s3d.extrude("ExtrudedProfile", profile, DEPTH)