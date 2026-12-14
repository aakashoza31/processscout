import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 20.0
CENTRAL_HOLE_DIAMETER = 30.0
CENTRAL_HOLE_DEPTH = HEIGHT - 2.0
VENT_HOLE_DIAMETER = 10.0
VENT_HOLE_COUNT = 4
RIB_THICKNESS = 2.0
RIB_WIDTH = WALL_THICKNESS * 0.8
RIB_HEIGHT = HEIGHT * 0.6
SLOT_WIDTH = 4.0
SLOT_LENGTH = OUTER_DIAMETER * 0.4

body = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
s3d.pocket(body, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=body.face("top"))
s3d.hole(body, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=body.face("top"))
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))

rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(VENT_HOLE_COUNT, 0).move(x=(OUTER_DIAMETER / 2 - WALL_THICKNESS) - RIB_WIDTH / 2), z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(body, ribs)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), HEIGHT + WALL_THICKNESS)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2, z=0, rz=45)
s3d.cut(body, slot)
s3d.soften(body, 2.0, angle=30)
s3d.chamfer(body, 1.0, angle=60)