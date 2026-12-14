import sand3d as s3d
import math

OUTER_RADIUS_TOP = 45
OUTER_RADIUS_BOTTOM = 35
INNER_RADIUS_TOP = 20
INNER_RADIUS_BOTTOM = 15
HEIGHT = 20
HOLE_DIAMETER = 10
HOLE_DEPTH = 12
CHAMFER_DIST = 1
SLOT_WIDTH = 4
SLOT_HEIGHT = 10
SLOT_DEPTH = (OUTER_RADIUS_TOP - INNER_RADIUS_TOP) / 2
POCKET_WIDTH = 30
POCKET_LENGTH = 15
POCKET_DEPTH = 4
CSK_DIAMETER = 6
CSK_DEPTH = 3

body = s3d.extrude("outer frustum", s3d.circle(OUTER_RADIUS_BOTTOM * 2), HEIGHT, taper=-math.degrees(math.atan((OUTER_RADIUS_TOP - OUTER_RADIUS_BOTTOM) / HEIGHT)))
inner = s3d.extrude("inner cavity", s3d.circle(INNER_RADIUS_BOTTOM * 2), HEIGHT + 4 * CHAMFER_DIST, taper=-math.degrees(math.atan((INNER_RADIUS_TOP - INNER_RADIUS_BOTTOM) / HEIGHT)))
inner = s3d.at(inner, z=-2 * CHAMFER_DIST)
s3d.cut(body, inner)
s3d.chamfer(body, CHAMFER_DIST, angle=1)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH)
slots = s3d.at(slot, on=s3d.ring(6, OUTER_RADIUS_TOP - SLOT_DEPTH / 2))
s3d.cut(body, slots)