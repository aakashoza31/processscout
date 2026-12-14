import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
HEIGHT = 30.0
DRAFT_ANGLE_DEG = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4
HOLE_RADIUS_OFFSET = 5.0
RIB_COUNT = 8
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0

inner_radius = INNER_DIAMETER / 2.0
wall_thickness = (OUTER_DIAMETER - INNER_DIAMETER) / 2.0
outer_radius = inner_radius + wall_thickness + HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
profile = s3d.poly([
    (inner_radius, 0),
    (inner_radius, HEIGHT - CHAMFER_DIST),
    (inner_radius + CHAMFER_DIST, HEIGHT),
    (outer_radius - CHAMFER_DIST, HEIGHT),
    (outer_radius, HEIGHT - CHAMFER_DIST),
    (outer_radius, 0),
])
body = s3d.at(s3d.revolve("AnnularBody", profile), z=RIB_HEIGHT / 2.0)
rib = s3d.extrude("RadialRib", s3d.rect(RIB_THICKNESS, RIB_THICKNESS), RIB_HEIGHT, both=True)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, inner_radius + RIB_THICKNESS / 2.0).move(z=RIB_HEIGHT / 2.0))
s3d.join(body, ribs)