import sand3d as s3d

OUTER_HALF_WIDTH = 170.0
OUTER_HALF_LENGTH = 270.0
WALL_THICKNESS = 5.0
EXTRUSION_OFFSET = 25.0
TRAY_DEPTH = 40.0
HOLE_CENTER_X = 120.0
HOLE_CENTER_Y = 220.0
HOLE_DIAMETER = 80.0

outer_width = 2 * OUTER_HALF_WIDTH
outer_length = 2 * OUTER_HALF_LENGTH
inner_width = outer_width - 2 * WALL_THICKNESS
inner_length = outer_length - 2 * WALL_THICKNESS
floor_thickness = WALL_THICKNESS / 2

tray = s3d.box("Tray", outer_width, outer_length, TRAY_DEPTH)
s3d.pocket(tray, s3d.rect(inner_width, inner_length), depth=TRAY_DEPTH - floor_thickness)
s3d.hole(tray, HOLE_DIAMETER, depth=TRAY_DEPTH, on=(HOLE_CENTER_X, HOLE_CENTER_Y))