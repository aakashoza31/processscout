import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 10.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
NUM_RIBS = 3
EDGE_CLEARANCE = 5.0
PATTERN_ROWS = 2
PATTERN_COLS = 4
PATTERN_HOLE_DIA = 3.0
PATTERN_DEPTH = PLATE_THICKNESS / 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
TAB_LENGTH = 15.0
TAB_WIDTH = 5.0
TAB_THICKNESS = 3.0

# The clipped outline is an 80 by 40 rectangle with 2 mm corner chamfers.
base = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
# Open cavity leaves a 2 mm perimeter wall and a 6 mm floor.
cavity = s3d.at(s3d.box("cavity", PLATE_LENGTH - 2 * SHELL_THICKNESS, PLATE_WIDTH - 2 * SHELL_THICKNESS, PLATE_THICKNESS - RIB_HEIGHT + SHELL_THICKNESS), z=RIB_HEIGHT)
s3d.cut(base, cavity)
# Four by two blind holes begin at the original top; only the portion in the floor cuts solid.
pattern_pitch_x = PLATE_LENGTH / (PATTERN_COLS + 1)
pattern_pitch_y = PLATE_WIDTH / (PATTERN_ROWS + 1)
pattern = s3d.grid(PATTERN_COLS, PATTERN_ROWS, pattern_pitch_x, pattern_pitch_y)
s3d.hole(base, PATTERN_HOLE_DIA, depth=PATTERN_DEPTH, on=pattern)
# Four mounting holes, inset from each edge by 8 mm.
mounts = s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET)
s3d.hole(base, HOLE_DIAMETER, on=mounts)
