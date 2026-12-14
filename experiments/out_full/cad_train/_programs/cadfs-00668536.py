import sand3d as s3d

OUTER_RADIUS = 25.32
HALF_HOLE_WIDTH = 7.25
HALF_HOLE_HEIGHT = 6.34
PLATE_THICKNESS = 2.54
PLATE_OFFSET = 25.4

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
opening_tool = s3d.at(s3d.extrude("SquareOpeningTool", s3d.rect(2 * HALF_HOLE_WIDTH, 2 * HALF_HOLE_HEIGHT), 3 * PLATE_THICKNESS), z=-PLATE_THICKNESS)
s3d.cut(plate, opening_tool)