import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
EDGE_FILLET_RADIUS = 2.0
PILOT_HOLE_DIAMETER = 2.0
PILOT_HOLE_SPACING = 6.0
PILOT_HOLE_COUNT = 8
CONNECTOR_HOLE_DIAMETER = 6.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0

panel = s3d.extrude("panel", s3d.poly([(-42.5, -30-5/6), (37.5, -30-5/6), (37.5, 15-5/6), s3d.arc(center=(40, 70/3), r=25/3, start=-90, end=126.87), (-42.5, 30-5/6)]), PANEL_THICKNESS)
s3d.fillet(panel, EDGE_FILLET_RADIUS, edges="side")
s3d.hole(panel, PILOT_HOLE_DIAMETER, on=s3d.grid(1, PILOT_HOLE_COUNT, 0, PILOT_HOLE_SPACING).move(x=-37.5, y=-29/6))
s3d.hole(panel, CONNECTOR_HOLE_DIAMETER, on=(-2.5, -5/6))
slot = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), 10)
s3d.at(slot, x=0, y=-143/6, z=-2.5)
s3d.cut(panel, slot)