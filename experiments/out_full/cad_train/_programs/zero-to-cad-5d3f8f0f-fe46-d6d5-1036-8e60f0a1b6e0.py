import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
SHELL_WALL = 5.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
FILLET_RADIUS = 4.0
HEX_SOCKET_FLAT = 10.0
HEX_SOCKET_DEPTH = 6.0
HEX_ROWS = 2
HEX_COLS = 3
HEX_SPACING_X = 20.0
HEX_SPACING_Y = 25.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 10.0

outer = s3d.extrude("outer", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
inner = s3d.extrude("inner", s3d.rect(PLATE_LENGTH - 2 * SHELL_WALL, PLATE_WIDTH - 2 * SHELL_WALL), PLATE_THICKNESS)
plate = s3d.cut(outer, inner)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
available_width = PLATE_LENGTH - 2 * SHELL_WALL - RIB_WIDTH
rib_count = int(available_width // RIB_SPACING) + 1
spacing_actual = available_width / (rib_count - 1)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH - 2 * SHELL_WALL, RIB_HEIGHT), on=s3d.grid(rib_count, 1, spacing_actual), z=PLATE_THICKNESS - SHELL_WALL)
s3d.join(plate, ribs)