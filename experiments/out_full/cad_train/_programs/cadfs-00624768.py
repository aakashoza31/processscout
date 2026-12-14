import sand3d as s3d
import math
OUTER_RADIUS = 8
SLOT_INNER_RADIUS = 6
SLOT_WIDTH = 2
BORE_APOTHEM = 3.75
EXTRUSION_DEPTH = 20
EXTRUSION_OFFSET = 25
SLOT_COUNT = 8
CIRCLE_SEGMENTS = 128

bore_radius = BORE_APOTHEM / math.cos(math.pi / 6)
slot_length = OUTER_RADIUS - SLOT_INNER_RADIUS + 2
slot_center_radius = (OUTER_RADIUS + SLOT_INNER_RADIUS) / 2 + 1

body = s3d.extrude("Part", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
slots = s3d.at(s3d.box("slot cutter", slot_length, SLOT_WIDTH, EXTRUSION_DEPTH + 2), on=s3d.ring(SLOT_COUNT, slot_center_radius), z=-1)
s3d.cut(body, slots)
bore = s3d.at(s3d.extrude("hex bore cutter", s3d.polygon(6, 2 * bore_radius), EXTRUSION_DEPTH + 2), z=-1)
s3d.cut(body, bore)