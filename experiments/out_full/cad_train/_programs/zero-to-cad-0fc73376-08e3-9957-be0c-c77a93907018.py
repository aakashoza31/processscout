import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
CAP_HEIGHT = 30.0
FILLET_RADIUS = 2.0
CENTRAL_HOLE_DIAMETER = 20.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 18.0
VENT_SLOT_SPACING_ANGLE = 120.0
BOTTOM_CHAMFER = 1.0
TOP_EDGE_FILLET = 1.5

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.hole(cap, OUTER_DIAMETER - 2 * WALL_THICKNESS, depth=CAP_HEIGHT)
rib = s3d.cylinder("Internal rib", OUTER_DIAMETER - WALL_THICKNESS, 15.0)
s3d.join(cap, rib)
slot = s3d.at(s3d.box("Vent slot cutter", VENT_SLOT_WIDTH, WALL_THICKNESS * 1.2, VENT_SLOT_HEIGHT), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, y=-WALL_THICKNESS * 1.2 / 2, z=-VENT_SLOT_HEIGHT / 2)
s3d.cut(cap, s3d.at(slot, on=s3d.ring(3, 0, angle=360)))
s3d.chamfer(cap, BOTTOM_CHAMFER, edges="bottom")
s3d.fillet(cap, TOP_EDGE_FILLET, edges="top")