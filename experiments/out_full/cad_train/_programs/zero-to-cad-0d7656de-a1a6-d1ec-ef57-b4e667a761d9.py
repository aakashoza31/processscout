import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = BASE_THICKNESS - 1.0
HOLE_COUNT = 8
HOLE_PITCH_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2.0

base_height = BASE_THICKNESS - RIB_HEIGHT
base = s3d.cylinder("spacer_base", 2 * OUTER_RADIUS, base_height)
rib = s3d.at(s3d.cylinder("peripheral_rib", 2 * (OUTER_RADIUS + RIB_WIDTH), BASE_THICKNESS), z=0)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))
s3d.hole(base, 2 * INNER_RADIUS, depth=BASE_THICKNESS + 2 * BASE_THICKNESS)
s3d.at(base, z=0)