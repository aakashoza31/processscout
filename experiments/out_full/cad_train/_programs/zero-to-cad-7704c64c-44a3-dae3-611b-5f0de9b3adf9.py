import sand3d as s3d

COVER_WIDTH = 80
COVER_LENGTH = 60
COVER_THICKNESS = 8
SHELL_WALL = 2
VENT_HOLE_DIAMETER = 2
VENT_HOLE_SPACING = 4
VENT_ROWS = 2
VENT_COLS = 3
RIB_HEIGHT = 2
RIB_WIDTH = 4
CHAMFER_DISTANCE = 0.5

base = s3d.box("Cover", COVER_WIDTH, COVER_LENGTH, COVER_THICKNESS)
s3d.pocket(base, s3d.rect(COVER_WIDTH - 2 * SHELL_WALL, COVER_LENGTH - 2 * SHELL_WALL), depth=SHELL_WALL, on=base.face("top"))
s3d.hole(base, VENT_HOLE_DIAMETER, depth=SHELL_WALL + 2 * CHAMFER_DISTANCE, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_HOLE_SPACING, VENT_HOLE_SPACING, on=base.face("bottom")))
rib_outer = s3d.extrude("Rib outer", s3d.rect(COVER_WIDTH + 2 * RIB_WIDTH, COVER_LENGTH + 2 * RIB_WIDTH), RIB_HEIGHT)
rib_inner = s3d.extrude("Rib inner", s3d.rect(COVER_WIDTH, COVER_LENGTH), RIB_HEIGHT + CHAMFER_DISTANCE)
rib = s3d.at(s3d.cut(rib_outer, rib_inner), z=COVER_THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")