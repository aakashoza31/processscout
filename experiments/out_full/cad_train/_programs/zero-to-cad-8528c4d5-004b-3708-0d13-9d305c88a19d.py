import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
HEX_OUTER_RADIUS = 30.0
HEX_INNER_RADIUS = 24.0
HEX_HEIGHT = 10.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 30.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
rib_inner = s3d.extrude("rib_inner", s3d.rect(BASE_LENGTH - 2 * RIB_WIDTH, BASE_WIDTH - 2 * RIB_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(base, rib)
ring = s3d.tube("ring", 2 * HEX_OUTER_RADIUS, 2 * HEX_INNER_RADIUS, HEX_HEIGHT)
ring = s3d.at(ring, z=BASE_THICKNESS - 2.0)
s3d.join(base, ring)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))