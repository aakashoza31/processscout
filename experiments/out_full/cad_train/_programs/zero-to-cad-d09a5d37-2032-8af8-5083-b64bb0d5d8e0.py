import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 5.2
HOLE_SPACING = 6.0
NUM_HOLES = 9
BEVEL_SIZE = 0.8
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_OFFSET = 5.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 6.0

panel = s3d.box("LaserEtchedPanel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
notch = s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, PANEL_THICKNESS + 2 * BEVEL_SIZE)
notch = s3d.at(notch, x=-PANEL_WIDTH / 2 + NOTCH_WIDTH / 2, y=0, z=PANEL_THICKNESS / 2 - (PANEL_THICKNESS + 2 * BEVEL_SIZE) / 2)
panel = s3d.cut(panel, notch)
row = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, 0).move(y=PANEL_HEIGHT / 2 - RIB_OFFSET - BEVEL_SIZE - 4.0)
panel = s3d.hole(panel, HOLE_CLEARANCE, on=row)
panel = s3d.chamfer(panel, BEVEL_SIZE, edges="all")