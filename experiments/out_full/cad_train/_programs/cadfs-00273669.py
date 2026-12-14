import sand3d as s3d

DEPTH = 40.64

# Rounded millimetre coordinates of the five vertices of the source sketch outline.
OUTLINE = [(0, -71.49), (113.35, 0), (32.51, 148.05), (-130.00, 133.26), (-117.32, -6.10)]

body = s3d.extrude("ExtrudedSketch", s3d.poly(OUTLINE), DEPTH)
s3d.at(body, x=8.33, y=-38.28)