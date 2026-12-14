import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_HEIGHT = 20.0
RAIL_THICKNESS = 12.0
SLOT_WIDTH = 8.0
SLOT_RADIUS = SLOT_WIDTH / 2.0
SLOT_DEPTH = 6.0
EDGE_RADIUS = 1.5
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 2.0
RIB_SPACING = 12.0

rail = s3d.box("rail", RAIL_THICKNESS, RAIL_HEIGHT, RAIL_LENGTH)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH), y=RAIL_HEIGHT / 2 - SLOT_DEPTH / 2, z=RAIL_LENGTH - SLOT_DEPTH)
s3d.cut(rail, slot)
round_slot = s3d.at(s3d.cylinder("slot_round", SLOT_WIDTH, SLOT_RADIUS), y=RAIL_HEIGHT / 2 - SLOT_DEPTH - SLOT_RADIUS / 2, z=RAIL_LENGTH - SLOT_RADIUS / 2)
s3d.cut(rail, round_slot)
rib_pocket = s3d.at(s3d.box("rib_pocket", RAIL_THICKNESS, RIB_WIDTH, RIB_HEIGHT), z=RAIL_LENGTH / 2)
s3d.cut(rail, rib_pocket)
s3d.chamfer(rail, CHAMFER_SIZE, angle=30)