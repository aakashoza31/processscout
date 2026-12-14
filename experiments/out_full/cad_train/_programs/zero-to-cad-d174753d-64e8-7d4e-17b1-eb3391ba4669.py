import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 32
PLATE_THICKNESS = 2
LUG_WIDTH = 26
LUG_DEPTH = 12
LUG_HEIGHT = 8
HOLE_DIAMETER = 4
LUG_Y = -20

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
lug = s3d.at(s3d.box("lug", LUG_WIDTH, LUG_DEPTH, LUG_HEIGHT), y=LUG_Y)
part = s3d.join(plate, lug)
s3d.hole(part, HOLE_DIAMETER, on=(0, LUG_Y))