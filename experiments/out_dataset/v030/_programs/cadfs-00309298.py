import sand3d as s3d

PLATE_HALF_WIDTH = 83
PLATE_HALF_DEPTH = 60
PLATE_BOTTOM = 13.32
PLATE_THICKNESS = 20
LUG_HALF_WIDTH = 36
LUG_CENTER_Y = -18.68
LUG_RADIUS = 36
LUG_BORE_RADIUS = 19
LUG_COUNTERBORE_RADIUS = 24
COUNTERBORE_DEPTH = 10
BOLT_X = 59
BOLT_Z = 32
BOLT_RADIUS = 9

plate = s3d.box("Bracket", 2 * PLATE_HALF_WIDTH, PLATE_THICKNESS, 2 * PLATE_HALF_DEPTH)
plate = s3d.at(plate, y=34)
lug = s3d.extrude("Lug arc", s3d.circle(2 * LUG_RADIUS), 2 * PLATE_HALF_DEPTH)
lug = s3d.at(lug, y=-8)
stem = s3d.box("Lug stem", 2 * LUG_HALF_WIDTH, 32, 2 * PLATE_HALF_DEPTH)
stem = s3d.at(stem, y=8)
s3d.join(plate, lug, stem)
s3d.hole(plate, 2 * LUG_BORE_RADIUS, on=s3d.Frame((0, -8, 120)))
s3d.pocket(plate, s3d.circle(2 * LUG_COUNTERBORE_RADIUS), depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, -8, 120)))
s3d.pocket(plate, s3d.circle(2 * LUG_COUNTERBORE_RADIUS), depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, -8, 0), normal=(0, 0, -1)))
s3d.hole(plate, 2 * BOLT_RADIUS, on=s3d.grid(2, 2, 2 * BOLT_X, 2 * BOLT_Z, on=s3d.Frame((0, 44, 0), normal=(0, 1, 0))))