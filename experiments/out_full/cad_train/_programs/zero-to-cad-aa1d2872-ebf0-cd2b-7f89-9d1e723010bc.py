import sand3d as s3d
COVER_WIDTH = 80.0
COVER_LENGTH = 60.0
WALL_THICKNESS = 4.0
SHELL_HEIGHT = 12.0
GROOVE_OFFSET = 5.0
GROOVE_DEPTH = 2.0
VENT_DIAMETER = 2.0
VENT_ROWS = 5
VENT_COLUMNS = 6
VENT_SPACING_X = 10.0
VENT_SPACING_Y = 8.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 1.0
RIB_HEIGHT = 4.0
RIB_SPACING_X = 15.0
RIB_SPACING_Y = 15.0
outer_width = COVER_WIDTH + 2 * WALL_THICKNESS
outer_length = COVER_LENGTH + 2 * WALL_THICKNESS
outer_height = SHELL_HEIGHT + 2 * WALL_THICKNESS
cover = s3d.box("Cover", outer_width, outer_length, outer_height)
s3d.at(cover, z=0)
s3d.cut(cover, s3d.at(s3d.box("Cavity", COVER_WIDTH, COVER_LENGTH, SHELL_HEIGHT), z=WALL_THICKNESS))
s3d.cut(cover, s3d.at(s3d.box("Groove", COVER_WIDTH - 2 * GROOVE_OFFSET, COVER_LENGTH - 2 * GROOVE_OFFSET, GROOVE_DEPTH), z=outer_height - GROOVE_DEPTH))
s3d.hole(cover, VENT_DIAMETER, depth=outer_height, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y))
cols = int((COVER_WIDTH - 2 * WALL_THICKNESS) / RIB_SPACING_X)
rows = int((COVER_LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING_Y)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.join(cover, s3d.at(ribs, on=s3d.grid(cols, rows, RIB_SPACING_X, RIB_SPACING_Y)))
s3d.chamfer(cover, CHAMFER_SIZE, edges="side")