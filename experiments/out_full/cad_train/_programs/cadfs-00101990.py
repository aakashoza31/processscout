import sand3d as s3d

X_LEFT = -18.67
X_RIGHT = 6.73
X_INNER = -5.97
X_STEP = 0.378
Y_BOTTOM = -12.6
Y_TOP = 12.8
Y_INNER = 0.103
Y_STEP = 7.18
DEPTH = 25.4
SECONDARY_DEPTH = 12.7

outline = [(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_TOP), (X_INNER, Y_TOP), (X_LEFT, Y_INNER)]
left_region = [(X_LEFT, Y_BOTTOM), (X_STEP, Y_BOTTOM), (X_STEP, Y_STEP), (X_INNER, Y_STEP), (X_LEFT, Y_INNER)]
main = s3d.extrude("FeatureSolid", s3d.poly(outline), DEPTH)
extension = s3d.at(s3d.extrude("Extension", s3d.poly(left_region), SECONDARY_DEPTH), z=-SECONDARY_DEPTH)
s3d.join(main, extension)