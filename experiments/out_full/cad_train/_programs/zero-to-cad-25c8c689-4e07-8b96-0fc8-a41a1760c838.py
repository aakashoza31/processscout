import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 120
PANEL_THICKNESS = 4
HOLE_DIAMETER = 7
HOLE_SPACING = 12
HOLE_COUNT = 8
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 6
RIB_HEIGHT = PANEL_HEIGHT - 20
NOTCH_WIDTH = 20
NOTCH_HEIGHT = 10

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
notch = s3d.at(s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, PANEL_THICKNESS + 1), x=-PANEL_WIDTH / 2 + NOTCH_WIDTH / 2, z=PANEL_THICKNESS / 2 + 0.5)
s3d.cut(panel, notch)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, 2), z=PANEL_THICKNESS)
s3d.join(panel, rib)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="side")