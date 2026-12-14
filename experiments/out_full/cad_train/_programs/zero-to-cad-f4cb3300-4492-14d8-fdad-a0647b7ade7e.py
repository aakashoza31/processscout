import sand3d as s3d

OUTER_DIAMETER = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIA = 7.0
BLIND_HOLE_DEPTH = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 20.0
MOUNT_HOLE_COUNT = 4
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
s3d.hole(plate, CENTRAL_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=(0, 0, PLATE_THICKNESS))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
rib_outer = s3d.extrude("rib", s3d.circle(CENTRAL_HOLE_DIA + 2 * RIB_WIDTH), RIB_HEIGHT)
rib_inner = s3d.extrude("rib opening", s3d.circle(CENTRAL_HOLE_DIA), RIB_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)