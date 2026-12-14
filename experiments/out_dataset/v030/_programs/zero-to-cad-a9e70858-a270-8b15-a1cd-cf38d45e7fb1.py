import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 100.0
PANEL_THICKNESS = 5.0
PILOT_HOLE_DIA = 5.0
PILOT_SPACING = 15.0
PILOT_COUNT = 6
CONNECTOR_HOLE_DIA = 10.0
CONNECTOR_SPACING_X = 30.0
CONNECTOR_SPACING_Y = 30.0
EDGE_CHAMFER = 1.0
SLOT_WIDTH = 60.0
SLOT_HEIGHT = 20.0
ARC_CONTROL = 10.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
s3d.chamfer(panel, EDGE_CHAMFER, edges="side")
s3d.hole(panel, PILOT_HOLE_DIA, on=s3d.grid(1, PILOT_COUNT, 0, PILOT_SPACING).move(y=-35))
s3d.hole(panel, CONNECTOR_HOLE_DIA, on=s3d.grid(2, 2, CONNECTOR_SPACING_X, CONNECTOR_SPACING_Y).move(y=35))
slot_profile = s3d.poly([
    s3d.arc(center=(SLOT_WIDTH / 2, 0), r=ARC_CONTROL, start=-90, end=90),
    (SLOT_WIDTH / 2 - ARC_CONTROL, SLOT_HEIGHT / 2),
    (-(SLOT_WIDTH / 2 - ARC_CONTROL), SLOT_HEIGHT / 2),
    s3d.arc(center=(-SLOT_WIDTH / 2, 0), r=ARC_CONTROL, start=90, end=270),
    (-(SLOT_WIDTH / 2 - ARC_CONTROL), -SLOT_HEIGHT / 2),
    (SLOT_WIDTH / 2 - ARC_CONTROL, -SLOT_HEIGHT / 2),
])
slot_tool = s3d.at(s3d.extrude("Slot cutter", slot_profile, PANEL_THICKNESS + 2), z=-1)
s3d.cut(panel, slot_tool)