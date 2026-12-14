import sand3d as s3d

PLATE_LENGTH = 140.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RECT_LENGTH = 12.5
RECT_WIDTH = 12.5
RECT_CENTER_X = -56.52
RECT_CENTER_Y = 10.5
MIRROR_AXIS_X = 2.23
CIRCLE_DIAMETER = 25.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, CIRCLE_DIAMETER, on=(2.23, -11.59))
# Rectangular openings are through pockets from the top face.
rect_profile = s3d.rect(RECT_LENGTH, RECT_WIDTH)
s3d.pocket(plate, rect_profile, depth=PLATE_THICKNESS, on=s3d.Frame((RECT_CENTER_X, RECT_CENTER_Y, PLATE_THICKNESS)))
mirrored_center_x = 2 * MIRROR_AXIS_X - RECT_CENTER_X
s3d.pocket(plate, rect_profile, depth=PLATE_THICKNESS, on=s3d.Frame((mirrored_center_x, RECT_CENTER_Y, PLATE_THICKNESS)))