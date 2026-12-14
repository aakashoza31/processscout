import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 5.0
CORNER_RADIUS = 3.0
HOLE_DIAMETER = 10.0
HOLE_SPACING = 12.0
EDGE_FILLET = 0.5
HOLE_COUNT = 5
TAB_WIDTH = 15.0
TAB_DEPTH = 8.0
POCKET_DEPTH = 2.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_RADIUS), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
pocket_frame = s3d.Frame((PANEL_WIDTH / 2, 0, PANEL_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(panel, s3d.rect(TAB_WIDTH, TAB_DEPTH), depth=POCKET_DEPTH, on=pocket_frame)
s3d.soften(panel, EDGE_FILLET, angle=20)
