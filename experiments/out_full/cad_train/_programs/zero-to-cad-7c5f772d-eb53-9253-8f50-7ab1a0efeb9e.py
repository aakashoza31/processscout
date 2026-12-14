import sand3d as s3d

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 10.0
LENGTH = 40.0
CHAMFER = 2.0
KNURL_HEIGHT = 1.0
KNURL_WIDTH = 4.0
KNURL_COUNT = 12
KNURL_OVERLAP = 0.2

body = s3d.revolve("Knurled hollow cylinder", [(INNER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, LENGTH - CHAMFER), (OUTER_DIAMETER / 2 - CHAMFER, LENGTH), (INNER_DIAMETER / 2 + CHAMFER, LENGTH), (INNER_DIAMETER / 2, LENGTH - CHAMFER)])
rib_radial_depth = KNURL_HEIGHT + KNURL_OVERLAP
rib_center_radius = OUTER_DIAMETER / 2 + (KNURL_HEIGHT - KNURL_OVERLAP) / 2
rib = s3d.box("rib", rib_radial_depth, KNURL_WIDTH, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(KNURL_COUNT, rib_center_radius))
s3d.join(body, ribs)