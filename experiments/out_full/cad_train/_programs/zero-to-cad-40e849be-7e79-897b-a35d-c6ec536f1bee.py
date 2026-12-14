import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 10.0
SHELL_WALL = 2.0
RAIL_HEIGHT = 8.0
RAIL_THICKNESS = 4.0
RAIL_TIP_CHAMFER = 0.8
VENT_HOLE_DIA = 3.0
VENT_SPACING = 10.0
VENT_ROWS = 4
VENT_COLS = 5
VENT_MARGIN = SHELL_WALL + 2.0
EMBED_DEPTH = 0.5

shell = s3d.extrude("Cover shell", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
s3d.pocket(shell, s3d.rect(COVER_LENGTH - 2 * SHELL_WALL, COVER_WIDTH - 2 * SHELL_WALL), depth=COVER_THICKNESS - SHELL_WALL, on=shell.face("top"))
shell = s3d.at(shell, y=-2)
rail = s3d.extrude("Guide rail", s3d.rect(COVER_LENGTH, RAIL_THICKNESS), RAIL_HEIGHT)
rail = s3d.at(rail, y=COVER_WIDTH / 2, z=COVER_THICKNESS - EMBED_DEPTH)
s3d.chamfer(rail, RAIL_TIP_CHAMFER, edges="side")
s3d.join(shell, rail)
vent_area_width = COVER_WIDTH - 2 * VENT_MARGIN
vent_area_length = COVER_LENGTH - 2 * VENT_MARGIN
vent_center_x = -vent_area_length / 2 + VENT_SPACING / 2
vent_center_y = COVER_WIDTH / 2 + RAIL_THICKNESS / 2 - 2 - vent_area_width / 2 + VENT_SPACING / 2
vents = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING).move(x=vent_center_x, y=vent_center_y)
s3d.hole(shell, VENT_HOLE_DIA, on=vents)