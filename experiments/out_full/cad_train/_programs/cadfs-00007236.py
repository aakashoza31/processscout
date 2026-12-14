import sand3d as s3d

PLATE_WIDTH = 203.2
PLATE_HEIGHT = 190.5
PLATE_THICKNESS = 3.97
CORNER_INSET_X = 7.9375
CORNER_INSET_Y = 6.35
CORNER_HOLE_RADIUS = 3.175
SMALL_HOLE_RADIUS = 1.19
SMALL_HOLE_SPACING = 38.1

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
corner_x = PLATE_WIDTH / 2 - CORNER_INSET_X
corner_y = PLATE_HEIGHT / 2 - CORNER_INSET_Y
corner_frames = s3d.grid(2, 2, 2 * corner_x, 2 * corner_y)
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, on=corner_frames)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=s3d.grid(1, 2, 0, SMALL_HOLE_SPACING))