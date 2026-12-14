import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
RIB_THICKNESS = 2
RIB_HEIGHT = 4
HOLE_DIAMETER = 5
CSK_DIAMETER = 9
CSK_ANGLE = 82
HOLE_DEPTH = PANEL_THICKNESS + RIB_HEIGHT
SPACING = 20
NUM_HOLES = 4
CHAMFER_SIZE = 0.5

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
outer = s3d.extrude("rib", s3d.rect(PANEL_WIDTH + 2 * RIB_THICKNESS, PANEL_HEIGHT + 2 * RIB_THICKNESS), RIB_HEIGHT)
inner = s3d.extrude("rib opening", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), RIB_HEIGHT)
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_SIZE, edges="top")
s3d.at(outer, z=PANEL_THICKNESS / 2)
s3d.join(panel, outer)
s3d.hole(panel, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.grid(NUM_HOLES, 1, SPACING))