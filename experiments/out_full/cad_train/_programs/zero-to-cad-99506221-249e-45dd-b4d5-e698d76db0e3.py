import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 5
POLYGON_DIAMETER = 5
POLYGON_SIDES = 4
ROTATION_DEGREES = 45
CUT_DEPTH = 5

plate = s3d.box("Box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
cutter = s3d.extrude("Polygon cutter", s3d.polygon(POLYGON_SIDES, POLYGON_DIAMETER), CUT_DEPTH, both=True)
cutter = s3d.at(cutter, rz=ROTATION_DEGREES, z=BOX_HEIGHT / 2)
s3d.cut(plate, cutter)