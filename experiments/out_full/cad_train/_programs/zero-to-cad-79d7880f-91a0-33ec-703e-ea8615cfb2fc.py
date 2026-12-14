import sand3d as s3d
import math
BASE_RADIUS = 40
THICKNESS = 4
DRAFT_ANGLE = 5
DRAFT_HEIGHT = 5
RIB_HEIGHT = 6
RIB_THICKNESS = 3
RIB_WIDTH = 2
RIB_POSITION_Z = 15
VENT_CENTER_RADIUS = 25
VENT_COUNT = 6
VENT_DIAMETER = 2
OUTER_RADIUS = BASE_RADIUS + THICKNESS
TOP_RADIUS = OUTER_RADIUS - DRAFT_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))

outer = s3d.dome("outer hemisphere", 2 * OUTER_RADIUS, OUTER_RADIUS)
inner = s3d.dome("inner hemisphere", 2 * BASE_RADIUS, BASE_RADIUS)
s3d.cut(outer, inner)
foot = s3d.extrude("draft rim", s3d.circle(2 * OUTER_RADIUS), DRAFT_HEIGHT, taper=DRAFT_ANGLE)
s3d.join(outer, foot)
rib = s3d.box("rib", RIB_HEIGHT, RIB_THICKNESS, RIB_WIDTH)
rib = s3d.at(rib, y=OUTER_RADIUS - RIB_THICKNESS / 2, z=RIB_POSITION_Z - RIB_WIDTH / 2)
s3d.join(outer, rib)
s3d.hole(outer, VENT_DIAMETER, depth=2 * (OUTER_RADIUS + DRAFT_HEIGHT + RIB_POSITION_Z + RIB_WIDTH), on=s3d.ring(VENT_COUNT, VENT_CENTER_RADIUS))