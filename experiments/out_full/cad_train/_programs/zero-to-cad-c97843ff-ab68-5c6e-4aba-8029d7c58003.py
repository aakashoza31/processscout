import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 3.5
HOLE_DIAMETER = 8.6
HOLE_SPACING = 12.0
HOLE_COUNT = 6
EDGE_CHAMFER = 0.8
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0

rib_overlap = EDGE_CHAMFER / 10
rib_total_depth = RIB_HEIGHT + rib_overlap
panel_bottom = rib_total_depth - rib_overlap
panel = s3d.at(s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), z=panel_bottom)
s3d.chamfer(panel, EDGE_CHAMFER)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=panel.face("top"))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING))
rib = s3d.box("Back reinforcement rib", PANEL_WIDTH, RIB_THICKNESS, rib_total_depth)
rib = s3d.at(rib, y=-PANEL_HEIGHT / 2 + RIB_HEIGHT / 2, z=0)
s3d.join(panel, rib)