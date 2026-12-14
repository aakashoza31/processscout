import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 80
PANEL_THICKNESS = 4
SLOT_LENGTH = 60
SLOT_WIDTH = 30
SLOT_RADIUS = SLOT_WIDTH / 2
CBORE_DIAMETER = 6
COUNTERBORE_DIAMETER = 12
CBORE_DEPTH = 5
COUNTERBORE_DEPTH = 2
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 20
CHAMFER_DIST = 1
RIB_HEIGHT = 2
RIB_WIDTH = 10
RIB_SPACING = 20

panel = s3d.at(s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS), z=2)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PANEL_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_DIST, both=True), z=4)
s3d.cut(panel, slot_tool)
s3d.hole(panel, CBORE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.grid(4, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs = s3d.at(s3d.extrude("Rear rib", s3d.rect(RIB_WIDTH, PANEL_HEIGHT), RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING), z=0)
s3d.join(panel, ribs)
s3d.chamfer(panel, CHAMFER_DIST, edges="side", angle=89)