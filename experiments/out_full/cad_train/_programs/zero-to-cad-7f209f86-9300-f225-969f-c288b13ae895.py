import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 60
BLOCK_HEIGHT = 20
RIB_HEIGHT = 3
RIB_WIDTH = 6
HOLE_DIAMETER = 12
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 12
MOUNT_HOLE_SPACING = 30

TOTAL_HEIGHT = BLOCK_HEIGHT + RIB_HEIGHT
RECESS_LENGTH = BLOCK_LENGTH - 2 * RIB_WIDTH
RECESS_WIDTH = BLOCK_WIDTH - 2 * RIB_WIDTH

plate = s3d.extrude("result", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), TOTAL_HEIGHT)
recess = s3d.at(s3d.box("top recess", RECESS_LENGTH, RECESS_WIDTH, RIB_HEIGHT), z=TOTAL_HEIGHT - RIB_HEIGHT)
s3d.cut(plate, recess)
s3d.hole(plate, HOLE_DIAMETER, depth=BLOCK_HEIGHT - RIB_HEIGHT, on=s3d.Frame((0, 0, TOTAL_HEIGHT - RIB_HEIGHT)))
side_hole_z = TOTAL_HEIGHT / 2 + MOUNT_HOLE_OFFSET
opposite_side_hole_z = TOTAL_HEIGHT / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, side_hole_z), normal=(1, 0, 0)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, side_hole_z), normal=(1, 0, 0)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, opposite_side_hole_z), normal=(1, 0, 0)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, opposite_side_hole_z), normal=(1, 0, 0))])
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)