import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
WIDTH = 10.0
TOOTH_COUNT = 12
TOOTH_HEIGHT = 2.0
TOOTH_WIDTH = 4.0
CHAMFER = 1.0
CENTRAL_HOLE_DIAMETER = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
arc_center_radius = outer_radius - 12.0
arc_radius = 13.0
arc_angle = math.degrees(math.atan2(WIDTH / 2, outer_radius - arc_center_radius))
profile = s3d.poly([
    (inner_radius + CHAMFER, WIDTH / 2),
    (outer_radius - CHAMFER, WIDTH / 2),
    (outer_radius, WIDTH / 2 - CHAMFER),
    s3d.arc(center=(arc_center_radius, 0), r=arc_radius, start=arc_angle, end=-arc_angle),
    (outer_radius, -WIDTH / 2 + CHAMFER),
    (outer_radius - CHAMFER, -WIDTH / 2),
    (inner_radius, -WIDTH / 2 + CHAMFER),
    (inner_radius, -WIDTH / 2),
])
ring = s3d.revolve("lock_ring", profile)
tooth_offset = inner_radius - TOOTH_HEIGHT / 2 + 1.0
cutter = s3d.box("tooth_slot", TOOTH_HEIGHT, TOOTH_WIDTH, WIDTH + 2.0)
s3d.cut(ring, s3d.at(cutter, on=s3d.ring(TOOTH_COUNT, tooth_offset)))