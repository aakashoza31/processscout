import sand3d as s3d

LENGTH = 70.0
INNER_DIA = 20.0
OUTER_DIA = 40.0
RIB_HEIGHT = 8.0
RIB_LEN = 15.0
CHAMFER_ANGLE = 30.0
CHAMFER_DIST = 2.0
MOUNT_HOLE_DIA = 5.0

inner_r = INNER_DIA / 2
outer_r = OUTER_DIA / 2
rib_outer_r = outer_r + RIB_HEIGHT
body = s3d.revolve("SprueBushing", [
    (inner_r, 0),
    (inner_r, LENGTH - RIB_LEN),
    (rib_outer_r, LENGTH - RIB_LEN),
    (rib_outer_r, LENGTH - CHAMFER_DIST),
    (rib_outer_r - CHAMFER_DIST, LENGTH),
    (inner_r + CHAMFER_DIST, LENGTH),
    (inner_r, LENGTH - CHAMFER_DIST),
])
shaft = s3d.cylinder("shaft", INNER_DIA, LENGTH - RIB_LEN)
s3d.join(body, shaft)