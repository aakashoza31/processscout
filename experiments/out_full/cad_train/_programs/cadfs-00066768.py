import sand3d as s3d

OUTER_HALF = 36.5
OUTER_SIZE = 2 * OUTER_HALF
PLATE_THICKNESS = 2.0
HOLE_RADIUS = 1.7
LARGE_HOLE_RADIUS = 3.0
HOLE_OFFSET = 20.0
LARGE_HOLE_Y = -12.3
SQUARE_HOLE_SIDE = 3.5

plate = s3d.box("Plate", OUTER_SIZE, OUTER_SIZE, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(4, HOLE_OFFSET))
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=s3d.Frame((0, LARGE_HOLE_Y, 0)))
squares = s3d.extrude("square cutters", s3d.rect(SQUARE_HOLE_SIDE, SQUARE_HOLE_SIDE), PLATE_THICKNESS * 2)
squares = s3d.at(squares, z=-PLATE_THICKNESS / 2, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.cut(plate, squares)