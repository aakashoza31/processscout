import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 12.0
RIB_HEIGHT = 6.0
COUNTERBORE_RADIUS = 8.0
COUNTERBORE_DEPTH = 8.0
RIB_OUTER_RADIUS = 15.0
RIB_INNER_RADIUS = 10.0
CORNER_PADDING = 10.0
MOUNT_HOLE_DIAMETER = 5.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("BasePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=(0, 0, BASE_THICKNESS))
rib_profile = s3d.circle(RIB_OUTER_RADIUS * 2)
rib_inner = s3d.circle(RIB_INNER_RADIUS * 2)
rib = s3d.extrude("SurroundingRib", s3d.offset(rib_profile, 0), RIB_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
rib = s3d.cut(rib, s3d.extrude("RibInner", rib_inner, RIB_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS))))
s3d.join(base, rib)
hole_x = BASE_LENGTH / 2 - CORNER_PADDING
hole_y = BASE_WIDTH / 2 - CORNER_PADDING
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))