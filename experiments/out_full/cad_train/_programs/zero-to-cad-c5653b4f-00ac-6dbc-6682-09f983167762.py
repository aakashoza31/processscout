import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 70.0
PANEL_THICKNESS = 3.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
CABLE_HOLE_DIAMETER = 2.0
CABLE_HOLE_SPACING = 10.0
CABLE_HOLE_COUNT = 7
CORNER_HOLE_DIAMETER = 3.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0
EDGE_CHAMFER = 0.5

panel = s3d.at(s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), z=5)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_WIDTH)
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING))
panel = s3d.join(panel, ribs)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=panel.face("top"))
s3d.hole(panel, CABLE_HOLE_DIAMETER, on=s3d.grid(CABLE_HOLE_COUNT, 1, CABLE_HOLE_SPACING).move(y=-PANEL_HEIGHT / 4, z=5))
s3d.hole(panel, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 20, PANEL_HEIGHT - 20).move(z=5))
s3d.chamfer(panel, EDGE_CHAMFER, angle=30)