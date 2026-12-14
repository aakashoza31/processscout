import sand3d as s3d
PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
THICKNESS = 4.0
EDGE_FILLET = 2.0
HOLE_DIA = 5.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
HOLE_MARGIN = 8.0
MOUNT_PIN_DIA = 8.0
MOUNT_PIN_HEIGHT = 6.0
EDGE_CHAMFER = 0.5
TAB_WIDTH = 6.0
TAB_HEIGHT = 12.0
RIB_WIDTH = 3.0
RIB_SPACING = 20.0
RIB_THICKNESS = 2.0
JOIN_OVERLAP = 0.001
panel = s3d.at(s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=EDGE_FILLET), THICKNESS), z=2)
s3d.hole(panel, HOLE_DIA, on=s3d.grid(6, 4, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-2, y=1))
pin = s3d.at(s3d.cylinder("MountPin", MOUNT_PIN_DIA, MOUNT_PIN_HEIGHT), z=2)
s3d.join(panel, pin)
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), on=s3d.grid(2, 1, PANEL_WIDTH + TAB_WIDTH - 2*JOIN_OVERLAP, 0).move(z=2))
s3d.join(panel, tabs)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PANEL_HEIGHT - 2*HOLE_MARGIN, RIB_THICKNESS), on=s3d.grid(3, 1, RIB_SPACING, 0).move(x=HOLE_MARGIN, z=0))
s3d.join(panel, ribs)