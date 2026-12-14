import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
HEIGHT = 15.0
CENTRAL_HOLE_DIAMETER = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 2.0
SLOT_COUNT = 8
CHAMFER_DISTANCE = 0.5

body = s3d.cylinder("ParametricRing", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
slot_radius = OUTER_RADIUS - SLOT_DEPTH / 2
slot = s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, slot_radius), z=HEIGHT / 2)
s3d.cut(body, slots)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")