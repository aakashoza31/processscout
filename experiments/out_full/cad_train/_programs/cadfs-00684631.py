import sand3d as s3d

OUTER_HALF_WIDTH = 38.1
OUTER_END_OFFSET = 50.8
OUTER_RADIUS = OUTER_HALF_WIDTH
INNER_HALF_WIDTH = 12.7
INNER_END_OFFSET = 28.8
INNER_RADIUS = INNER_HALF_WIDTH
BOLT_OFFSET = 25.4
BOLT_RADIUS = 6.35
SLOT_INNER_X = 19.05
SLOT_OUTER_X = 31.75
SLOT_HALF_HEIGHT = 12.7
THICKNESS = 25.4

part = s3d.extrude("part", s3d.poly([
    s3d.arc((0, OUTER_END_OFFSET), OUTER_RADIUS, start=0, end=180),
    s3d.arc((0, -OUTER_END_OFFSET), OUTER_RADIUS, start=180, end=360),
]), THICKNESS)
opening = s3d.poly([
    s3d.arc((0, INNER_END_OFFSET), INNER_RADIUS, start=0, end=180),
    s3d.arc((0, -INNER_END_OFFSET), INNER_RADIUS, start=180, end=360),
])
s3d.cut(part, s3d.extrude("opening cutter", opening, 3 * THICKNESS, on=s3d.Frame((0, 0, -THICKNESS))))
s3d.hole(part, 2 * BOLT_RADIUS, on=s3d.grid(2, 2, 2 * BOLT_OFFSET, 2 * BOLT_OFFSET))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_OUTER_X - SLOT_INNER_X, 2 * SLOT_HALF_HEIGHT), 3 * THICKNESS)
s3d.cut(part, s3d.at(s3d.copy(slot), x=-(SLOT_OUTER_X + SLOT_INNER_X) / 2, z=-THICKNESS))
s3d.cut(part, s3d.at(slot, x=(SLOT_OUTER_X + SLOT_INNER_X) / 2, z=-THICKNESS))