import sand3d as s3d

OUTER_WIDTH = 40.0
OUTER_LENGTH = 90.0
WALL_THICKNESS = 5.0
BASE_Z = 25.0
FLOOR_THICKNESS = 2.0
WALL_HEIGHT = 10.0
CHAMFER_WIDTH = 5.0

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_LENGTH, WALL_HEIGHT)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
straight_height = WALL_HEIGHT - FLOOR_THICKNESS - CHAMFER_WIDTH
straight_cavity = s3d.extrude("Straight cavity", s3d.rect(inner_width, inner_length), straight_height)
straight_cavity = s3d.at(straight_cavity, z=FLOOR_THICKNESS)
flare = s3d.extrude("Flared cavity", s3d.rect(inner_width, inner_length), CHAMFER_WIDTH, taper=-45)
flare = s3d.at(flare, z=FLOOR_THICKNESS + straight_height)
s3d.cut(tray, straight_cavity, flare)