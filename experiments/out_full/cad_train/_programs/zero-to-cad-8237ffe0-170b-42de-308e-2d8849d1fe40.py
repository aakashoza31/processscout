import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 60.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CHAMFER_DISTANCE = 2.0
PENTAGON_DIAMETER = 10.0
GRID_ROWS = 3
GRID_COLS = 3
EDGE_MARGIN = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0

INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - WALL_THICKNESS
SPACING_X = (INNER_LENGTH - 2 * EDGE_MARGIN) / (GRID_COLS - 1)
SPACING_Y = (INNER_HEIGHT - 2 * EDGE_MARGIN) / (GRID_ROWS - 1)
CUTTER_DEPTH = OUTER_WIDTH + 2 * WALL_THICKNESS

outer = s3d.box("Outer", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.chamfer(outer, CHAMFER_DISTANCE)
inner = s3d.at(s3d.box("Inner cavity", INNER_LENGTH, INNER_WIDTH, INNER_HEIGHT), z=WALL_THICKNESS / 2)
s3d.cut(outer, inner)

rib = s3d.at(s3d.box("Wall rib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT), y=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=(OUTER_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(outer, rib)
rib = s3d.at(s3d.box("Wall rib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT), y=-OUTER_WIDTH / 2 + WALL_THICKNESS / 2, z=(OUTER_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(outer, rib)

cutter = s3d.extrude("Pentagonal cutter", s3d.polygon(5, PENTAGON_DIAMETER), CUTTER_DEPTH, both=True)
cutter = s3d.at(cutter, rx=90, rz=90)
plane = s3d.Frame(origin=(0, 0, OUTER_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
frames = s3d.grid(GRID_COLS, GRID_ROWS, SPACING_X, SPACING_Y, on=plane)
cutter = s3d.at(cutter, on=frames)
s3d.cut(outer, cutter)