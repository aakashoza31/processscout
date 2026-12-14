import sand3d as s3d

X_LEFT = -269.41
Z_TOP = 269.41
Z_BOTTOM = -71.84
Z_INNER = 197.57
OFFSET = 25.4
DEPTH = 19.05

profile = s3d.poly([(X_LEFT, 0), (0, Z_TOP), (0, Z_INNER), (X_LEFT, Z_BOTTOM)])
part = s3d.extrude("ExtrudedSketch", profile, DEPTH)
s3d.at(part, rx=90, y=OFFSET, z=-Z_BOTTOM)