import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 1.5
CONDUIT_LENGTH = 80.0
HOLE_DIAMETER = 3.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 12.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 5.0
POLYGON_SIDES = 6

body = s3d.extrude("conduit", s3d.polygon(POLYGON_SIDES, OUTER_RADIUS), CONDUIT_LENGTH)
s3d.at(body, rz=30)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_SIZE), WALL_THICKNESS + SLOT_DEPTH)
slot = s3d.at(slot, z=CONDUIT_LENGTH - SLOT_DEPTH)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER)