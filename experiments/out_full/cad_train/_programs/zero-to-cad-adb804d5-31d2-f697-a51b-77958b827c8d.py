import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 50
BRACKET_THICKNESS = 12
WALL_THICKNESS = 2
OPENING_WIDTH = 30
OPENING_HEIGHT = 20
RIB_WIDTH = 8
RIB_HEIGHT = 6
RIB_SPACING = 15
RIB_DEPTH = 3
HOLE_DIAMETER = 5
HOLE_SPACING = 12
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_SIZE = 1

rib_count = int((BRACKET_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING) + 1
cutter_depth = WALL_THICKNESS * 2
hole_depth = BRACKET_THICKNESS + RIB_DEPTH + WALL_THICKNESS
inner = s3d.box("cavity tool", BRACKET_LENGTH - 2 * WALL_THICKNESS, BRACKET_WIDTH - 2 * WALL_THICKNESS, BRACKET_THICKNESS - 2 * WALL_THICKNESS)
outer = s3d.box("bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
opening = s3d.box("opening tool", OPENING_WIDTH, cutter_depth, OPENING_HEIGHT)
opening = s3d.at(opening, y=BRACKET_WIDTH / 2 - WALL_THICKNESS / 2, z=BRACKET_THICKNESS / 2 - OPENING_HEIGHT / 2)
s3d.cut(outer, opening)
ribs = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING)
ribs = s3d.at(ribs, on=rib_frames, z=BRACKET_THICKNESS - RIB_DEPTH)
s3d.join(outer, ribs)
s3d.hole(outer, HOLE_DIAMETER, depth=hole_depth, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=BRACKET_THICKNESS))
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)