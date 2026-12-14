import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 20.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 6.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 20.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 5.0

base = s3d.extrude("Spacer", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(base, INNER_DIAMETER)
groove = s3d.extrude("Groove", s3d.circle(OUTER_DIAMETER - 2 * GROOVE_DEPTH), GROOVE_WIDTH)
groove = s3d.at(groove, z=(THICKNESS - GROOVE_WIDTH) / 2)
s3d.cut(base, groove)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, MOUNT_HOLE_SPACING))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_SIZE), RIB_DEPTH)
rib = s3d.at(rib, z=THICKNESS)
s3d.join(base, rib)