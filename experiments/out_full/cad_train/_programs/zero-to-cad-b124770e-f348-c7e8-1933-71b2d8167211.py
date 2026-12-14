import sand3d as s3d

BODY_RADIUS = 35.0
BODY_HEIGHT = 20.0
SLOT_WIDTH = 22.0
SLOT_HEIGHT = 10.0
SLOT_DEPTH = 6.0
FILLET_RADIUS = 1.5
BOLT_CIRCLE_RADIUS = 22.0
BOLT_HOLE_DIAMETER = 4.5
BOLT_HOLE_COUNT = 4
CHAMFER_DISTANCE = 0.8

body = s3d.at(s3d.cylinder("Part", 2 * BODY_RADIUS, BODY_HEIGHT), rx=-90)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=FILLET_RADIUS), SLOT_DEPTH)
slot = s3d.at(slot, rx=90, y=BODY_HEIGHT, z=-SLOT_HEIGHT / 2)
body = s3d.cut(body, slot)
s3d.hole(body, BOLT_HOLE_DIAMETER, depth=BODY_HEIGHT, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_CIRCLE_RADIUS).turn(rx=90))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom")