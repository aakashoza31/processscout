import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 8.0
MARGIN = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 2.0
RIB_SPACING = 8.0
VENT_DIAMETER = 4.0
VENT_ROWS = 4
VENT_COLS = 5
VENT_SPACING = 12.0
EDGE_CHAMFER = 1.0

rib_span = WIDTH - 2 * MARGIN
usable_height = HEIGHT - 2 * MARGIN
rib_count = int(usable_height // RIB_SPACING) + 1
base = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT, chamfer=EDGE_CHAMFER), THICKNESS)
ribs = s3d.at(s3d.box("Rib", rib_span, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_SPACING), z=THICKNESS)
s3d.join(base, ribs)
s3d.hole(base, VENT_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING), depth=THICKNESS + RIB_HEIGHT)