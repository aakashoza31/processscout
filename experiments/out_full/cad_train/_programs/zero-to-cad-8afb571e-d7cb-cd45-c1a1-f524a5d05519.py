import sand3d as s3d

HEIGHT = 80.0
OUTER_RADIUS_BOTTOM = 30.0
OUTER_RADIUS_TOP = 25.0
INNER_RADIUS_BOTTOM = 10.0
INNER_RADIUS_TOP = 12.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4
HOLE_RADIUS = 20.0
KEY_SLOT_WIDTH = 6.0
KEY_SLOT_HEIGHT = 12.0
FLANGE_WIDTH = 5.0
FLANGE_EXTRA = 5.0

body = s3d.extrude("Body", s3d.circle(OUTER_RADIUS_BOTTOM * 2), HEIGHT, taper=3.58)
bore = s3d.extrude("Bore", s3d.circle(INNER_RADIUS_BOTTOM * 2), HEIGHT, taper=-1.43)
s3d.cut(body, bore)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
slot_depth = HEIGHT + 2 * (CHAMFER_DISTANCE + 1.0)
slot = s3d.at(s3d.box("Key slot", KEY_SLOT_WIDTH, KEY_SLOT_HEIGHT, slot_depth), x=OUTER_RADIUS_BOTTOM - KEY_SLOT_WIDTH / 2, z=-(CHAMFER_DISTANCE + 1.0))
s3d.cut(body, slot)
flange = s3d.tube("Flange", (OUTER_RADIUS_TOP + FLANGE_EXTRA) * 2, OUTER_RADIUS_TOP * 2, FLANGE_WIDTH)
flange = s3d.at(flange, z=HEIGHT - FLANGE_WIDTH)
s3d.join(body, flange)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS), depth=slot_depth)