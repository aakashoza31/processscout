import sand3d as s3d
import math

OUTER_HEX_RADIUS = 21.5
OUTER_HEX_FLAT_Y = 18.62
PLATE_THICKNESS = 4.0
SLOT_DEPTH = 2.0
EDGE_FILLET_RADIUS = 1.8
SLOT_COUNT = 16
SLOT_INNER_RADIUS = 8.2
SLOT_OUTER_RADIUS = 13.5
SLOT_HALF_ANGLE = 7.8

body = s3d.extrude("Hexagonal plate", s3d.polygon(6, 2 * OUTER_HEX_RADIUS), PLATE_THICKNESS)
slots = s3d.extrude("Slot cutter", s3d.poly([(SLOT_INNER_RADIUS, 0), (SLOT_OUTER_RADIUS * math.cos(math.radians(SLOT_HALF_ANGLE)), -SLOT_OUTER_RADIUS * math.sin(math.radians(SLOT_HALF_ANGLE))), (SLOT_OUTER_RADIUS * math.cos(math.radians(SLOT_HALF_ANGLE)), SLOT_OUTER_RADIUS * math.sin(math.radians(SLOT_HALF_ANGLE)))]), SLOT_DEPTH)
s3d.cut(body, s3d.at(slots, on=s3d.ring(SLOT_COUNT, 0).move(z=PLATE_THICKNESS - SLOT_DEPTH)))
s3d.chamfer(body, EDGE_FILLET_RADIUS, edges="side", angle=30)
