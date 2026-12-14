import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 100.0
PANEL_THICKNESS = 3.0
EDGE_ROLL_RADIUS = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 2.0
HOLE_SPACING = 12.0
HOLE_START_Y = -30.0
CONNECTOR_HOLE_DIAMETER = 6.0
CONNECTOR_HOLE_SPACING = 20.0
RIB_WIDTH = 40.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 1.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 5.0
ARC_RADIUS = 10.0
Y_SHIFT = 2.25

panel = s3d.at(s3d.extrude("panel", s3d.poly([
    (-40.0, -47.75), (-40.0, 42.25),
    s3d.arc(center=(-30.0, 42.25), r=10.0, start=180, end=90),
    (30.0, 52.25),
    s3d.arc(center=(30.0, 42.25), r=10.0, start=90, end=0),
    (40.0, -47.75)
]), PANEL_THICKNESS), z=5.0)
rolled = s3d.at(s3d.cylinder("rolled_edge", 2 * EDGE_ROLL_RADIUS, PANEL_THICKNESS), x=35.0, y=-49.25, z=5.0, rx=90)
rib = s3d.at(s3d.box("reinforcement_rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=Y_SHIFT, z=4.0)
s3d.join(panel, rolled, rib)
slot = s3d.at(s3d.box("cable_slot_cutter", SLOT_WIDTH, SLOT_HEIGHT, 10.0), y=37.25, z=1.5)
s3d.cut(panel, slot)
s3d.hole(panel, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(1, 7, 0, HOLE_SPACING).move(y=-27.75).move(z=8.0))
s3d.hole(panel, CONNECTOR_HOLE_DIAMETER, on=s3d.grid(3, 2, CONNECTOR_HOLE_SPACING, CONNECTOR_HOLE_SPACING).move(x=-25.0, y=-27.75).move(z=8.0))