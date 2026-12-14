import sand3d as s3d

OUTER_RADIUS = 40
BODY_HEIGHT = 30
PAD_RADIUS = 15
PAD_DEPTH = 5
SLOT_WIDTH = 20
SLOT_HEIGHT = 8
HOLE_DIAMETER = 4
HOLE_SPACING_RADIUS = PAD_RADIUS * 0.5
CHAMFER_SIZE = 1

part = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.pocket(part, s3d.circle(PAD_RADIUS * 2), depth=PAD_DEPTH, on=part.face("top"))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=CHAMFER_SIZE), BODY_HEIGHT + 2 * BODY_HEIGHT * 0.1, both=True)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(3, HOLE_SPACING_RADIUS))