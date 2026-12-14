import sand3d as s3d

OUTER_DIAMETER = 80
SHELL_HEIGHT = 20
WALL_THICKNESS = 4
CENTER_HOLE_DIAMETER = 30
RIB_COUNT = 6
RIB_THICKNESS = 3
RIB_HEIGHT = 8
VENT_SLOT_WIDTH = 10
VENT_SLOT_HEIGHT = 4
VENT_ROWS = 3
VENT_COLS = 5
VENT_SPACING_X = 12
VENT_SPACING_Y = 12

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_radius = inner_radius + RIB_THICKNESS / 2
shell = s3d.tube("shell", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, SHELL_HEIGHT)
shell = s3d.at(shell, z=SHELL_HEIGHT / 2)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, SHELL_HEIGHT), on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(shell, ribs)