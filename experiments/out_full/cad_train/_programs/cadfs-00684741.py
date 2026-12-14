import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 145.0
PLATE_DEPTH = 8.0
CORNER_CHAMFER = 5.0
SMALL_HOLE_DIAMETER = 3.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 3.0
HOLE_COUNT = 6
HOLE_SPACING = 25.4

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CORNER_CHAMFER), PLATE_DEPTH)
left_holes = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING)
right_holes = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).move(x=11)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=left_holes)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=right_holes)
bottom = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
left_counterbores = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=bottom)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=left_counterbores, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))