import sand3d as s3d

SLAB_LENGTH = 100.0
SLAB_WIDTH = 80.0
SLAB_THICKNESS = 10.0
HEX_FLAT_TO_FLAT = 10.0
HEX_ROWS = 4
HEX_COLS = 5
HEX_SPACING_X = 1.5 * HEX_FLAT_TO_FLAT
HEX_SPACING_Y = (HEX_FLAT_TO_FLAT * 0.75) * 2
SLOT_FILLET = 0.5
EDGE_CHAMFER = 1.0
M3_HOLE_DIAMETER = 3.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 25.0
HOLE_START_X = 20.0
HOLE_START_Y = 20.0

slab = s3d.box("Slab", SLAB_LENGTH, SLAB_WIDTH, SLAB_THICKNESS)
s3d.chamfer(slab, EDGE_CHAMFER)
hex_tool = s3d.extrude("Rounded hex cutter", s3d.polygon(6, HEX_FLAT_TO_FLAT), SLAB_THICKNESS)
s3d.fillet(hex_tool, SLOT_FILLET, edges="side")
hex_frames = [s3d.Frame((-SLAB_LENGTH / 2 + HEX_SPACING_X / 2 + col * HEX_SPACING_X, -SLAB_WIDTH / 2 + HEX_SPACING_Y / 2 + row * HEX_SPACING_Y + (HEX_SPACING_Y / 2 if col % 2 else 0), 0)) for col in range(HEX_COLS) for row in range(HEX_ROWS)]
s3d.cut(slab, s3d.at(hex_tool, on=hex_frames))
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-SLAB_LENGTH / 2 + HOLE_START_X + HOLE_SPACING_X, y=-SLAB_WIDTH / 2 + HOLE_START_Y + HOLE_SPACING_Y / 2)
s3d.hole(slab, M3_HOLE_DIAMETER, on=holes)
