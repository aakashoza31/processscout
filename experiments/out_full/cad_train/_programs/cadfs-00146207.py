import sand3d as s3d
WIDTH = 229.7
THICKNESS = 108.42
LENGTH = 304.8
FILLET_RADIUS = 12.7
HOLE_DEPTH = 25.4
part = s3d.box("Part", WIDTH, THICKNESS, LENGTH)
s3d.fillet(part, FILLET_RADIUS)
# Broad-face pocket centres (x, z above the base, diameter), rounded to 0.01 mm from the source.
HOLES = [(-114.30, 231.54, 31.27), (63.50, 214.98, 30.60), (31.44, 134.62, 64.63), (0.00, 152.40, 43.19)]
FACE = s3d.Frame((0, THICKNESS / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(part, 31.27, depth=HOLE_DEPTH, on=FACE.move(x=-114.30, y=231.54))
s3d.hole(part, 30.60, depth=HOLE_DEPTH, on=FACE.move(x=63.50, y=214.98))
s3d.hole(part, 64.63, depth=HOLE_DEPTH, on=FACE.move(x=31.44, y=134.62))
s3d.hole(part, 43.19, depth=HOLE_DEPTH, on=FACE.move(x=0.00, y=152.40))