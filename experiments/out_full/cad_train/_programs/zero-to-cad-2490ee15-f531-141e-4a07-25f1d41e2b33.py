import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 5.0
CHAMFER_DISTANCE = 2.0
KEYWAY_LENGTH = 60.0
KEYWAY_WIDTH = 8.0
KEYWAY_OFFSET_FROM_EDGE = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

flange = s3d.box("Flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS)
s3d.chamfer(flange, CHAMFER_DISTANCE)
keyway_center_x = -FLANGE_LENGTH / 2 + KEYWAY_OFFSET_FROM_EDGE + KEYWAY_LENGTH / 2
keyway = s3d.at(s3d.extrude("keyway cutter", s3d.rect(KEYWAY_LENGTH, KEYWAY_WIDTH), FLANGE_THICKNESS * 3), x=keyway_center_x, z=-FLANGE_THICKNESS)
s3d.cut(flange, keyway)
holes = s3d.grid(2, 2, FLANGE_LENGTH - 2 * MOUNT_HOLE_OFFSET, FLANGE_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=holes)
rib_count = int(FLANGE_LENGTH / RIB_SPACING)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, FLANGE_WIDTH * 0.6), RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-FLANGE_LENGTH / 2 + RIB_SPACING / 2 + (rib_count - 1) * RIB_SPACING / 2), z=FLANGE_THICKNESS)
s3d.join(flange, ribs)