import sand3d as s3d
OUTER_RADIUS = 45
PITCH_RADIUS = 38
HOLE_RADIUS = 3.5
HOLE_COUNT = 16
PLATE_THICKNESS = 10
PLATE_OFFSET = 25
SQUARE_HALF_WIDTH = 15
DIAMOND_TIP = 21.21
plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, PITCH_RADIUS))
square_tool = s3d.at(s3d.extrude("Square opening tool", s3d.rect(SQUARE_HALF_WIDTH * 2, SQUARE_HALF_WIDTH * 2), PLATE_THICKNESS + 2), z=-1)
diamond_tool = s3d.at(s3d.extrude("Diamond opening tool", s3d.polygon(4, DIAMOND_TIP * 2), PLATE_THICKNESS + 2), z=-1)
s3d.cut(plate, square_tool, diamond_tool)