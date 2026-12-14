import sand3d as s3d

OUTER_RADIUS = 75
INNER_RADIUS = 50
PLATE_THICKNESS = 6
CUT_HALF_WIDTH = 7.5
CUT_SPACING_Y = 55
HOLE_RADIUS = 4.5
HOLE_OFFSET = 42.43

plate = s3d.extrude("Annular plate", s3d.circle(2 * OUTER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
slot_tool = s3d.at(s3d.box("rectangular cut", 2 * CUT_HALF_WIDTH, 1, PLATE_THICKNESS + 2), y=CUT_SPACING_Y, z=-1)
s3d.cut(plate, slot_tool)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_OFFSET, HOLE_OFFSET))