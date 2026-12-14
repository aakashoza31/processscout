import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 100.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 8.0
RIB_DEPTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 25.0
HOLE_COUNT_X = 3
HOLE_COUNT_Y = 3

plate = s3d.at(s3d.box("Part", BASE_WIDTH, BASE_THICKNESS, BASE_HEIGHT), y=-BASE_THICKNESS / 2)
rib_x = -(BASE_WIDTH / 2 - RIB_WIDTH / 2)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, BASE_HEIGHT), x=rib_x, y=-BASE_THICKNESS - RIB_DEPTH / 2)
s3d.join(plate, rib)
hole_frames = s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, -BASE_THICKNESS / 2, BASE_HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)