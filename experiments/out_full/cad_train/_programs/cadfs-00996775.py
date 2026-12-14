import sand3d as s3d
OUTER_HALF = 69.85
OPENING_HALF_X = 50.8
OPENING_HALF_Y = 38.1
PLATE_THICKNESS = 12.7

plate = s3d.extrude("Plate", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), PLATE_THICKNESS)
opening_tool = s3d.extrude("Opening tool", s3d.rect(2 * OPENING_HALF_X, 2 * OPENING_HALF_Y), PLATE_THICKNESS + 2, both=True)
opening_tool = s3d.at(opening_tool, z=PLATE_THICKNESS / 2)
s3d.cut(plate, opening_tool)