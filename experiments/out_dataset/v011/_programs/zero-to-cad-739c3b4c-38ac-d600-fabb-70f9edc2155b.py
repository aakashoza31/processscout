import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 3
BORDER_BEVEL = 1
HOLE_DIAMETER = 5
CSK_DIAMETER = 9
CSK_ANGLE = 82
HOLE_SPACING = 12
RIB_THICKNESS = 2
RIB_WIDTH_IN_Y = 5
RIB_WIDTH_IN_X = 5

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=BORDER_BEVEL), PANEL_THICKNESS, both=True)
rib = s3d.box("Horizontal rib", PANEL_WIDTH - 10, RIB_WIDTH_IN_Y, RIB_THICKNESS)
rib_twin = s3d.box("Vertical rib", RIB_WIDTH_IN_X, PANEL_HEIGHT - 10, RIB_THICKNESS)
s3d.join(panel, rib, rib_twin)
panel = s3d.transform(panel, z=PANEL_THICKNESS / 2)
s3d.hole(panel, HOLE_DIAMETER, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.grid(7, 1, HOLE_SPACING))