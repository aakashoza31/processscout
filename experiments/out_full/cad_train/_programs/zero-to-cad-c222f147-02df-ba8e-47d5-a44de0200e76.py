import sand3d as s3d
import math

VERTICAL_HEIGHT = 50.0
INNER_RADIUS = 20.0
OUTER_RADIUS = 35.0
FILLET_RADIUS = 5.0
EDGE_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 8.0
HOLE_START_OFFSET = 10.0
SLOT_WIDTH = 15.0
SLOT_HEIGHT = 6.0
SLOT_CENTER_HEIGHT = 25.0
SLOT_DEPTH = 5.0
HOLE_COUNT = 4

arc_radius = math.sqrt(((OUTER_RADIUS - INNER_RADIUS) / 2) ** 2 + (FILLET_RADIUS / 2) ** 2)
arc_start = math.degrees(math.atan2(FILLET_RADIUS / 2, -(OUTER_RADIUS - INNER_RADIUS) / 2))
arc_end = 360 - arc_start
bracket = s3d.revolve("bracket", [(INNER_RADIUS, 0), (INNER_RADIUS, VERTICAL_HEIGHT), s3d.arc(center=((INNER_RADIUS + OUTER_RADIUS) / 2, VERTICAL_HEIGHT - FILLET_RADIUS / 2), r=arc_radius, start=arc_start, end=arc_end - 360), (OUTER_RADIUS, VERTICAL_HEIGHT), (OUTER_RADIUS, 0)])
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).move(x=(INNER_RADIUS + OUTER_RADIUS) / 2, y=HOLE_START_OFFSET))
slot = s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT), x=OUTER_RADIUS - SLOT_DEPTH / 2, z=SLOT_CENTER_HEIGHT - SLOT_HEIGHT / 2)
s3d.cut(bracket, slot)
s3d.chamfer(bracket, EDGE_CHAMFER, angle=math.degrees(0.3))