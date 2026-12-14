import sand3d as s3d

SIDE = 25.4
HOLE_RADIUS = 6.35
NOTCH_DEPTH = 3.81
NOTCH_WIDTH = 6.35
EXTRUSION_DEPTH = 6.35
EXTRUSION_OFFSET = 25.4

plate = s3d.box("Part", SIDE, SIDE, EXTRUSION_DEPTH)
notch = s3d.box("notch", NOTCH_DEPTH + 1, NOTCH_WIDTH, EXTRUSION_DEPTH + 2)
notch = s3d.at(notch, x=SIDE / 2 - NOTCH_DEPTH / 2, z=-1)
s3d.cut(plate, notch)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, 0))