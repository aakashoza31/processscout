import sand3d as s3d
BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 30.0
TOP_CHAMFER = 2.0
THROUGH_HOLE_DIAMETER = 6.0
THROUGH_HOLE_OFFSET_X = 20.0
THROUGH_HOLE_OFFSET_Y = 25.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, TOP_CHAMFER, edges="top")
stem = s3d.at(s3d.box("RibStem", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), z=BLOCK_HEIGHT)
flange = s3d.at(s3d.box("RibFlange", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), y=-RIB_THICKNESS / 2, z=BLOCK_HEIGHT + RIB_HEIGHT)
s3d.join(part, stem, flange)
side_face_center_z = BLOCK_HEIGHT / 2 - TOP_CHAMFER**2 / (6 * (BLOCK_HEIGHT - TOP_CHAMFER / 2))
upper_hole_z = side_face_center_z + MOUNT_HOLE_SPACING / 2
mount_depth = BLOCK_LENGTH + 2 * TOP_CHAMFER
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=mount_depth, on=s3d.Frame((BLOCK_LENGTH / 2, 0, upper_hole_z), normal=(1, 0, 0)))
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=mount_depth, on=s3d.Frame((BLOCK_LENGTH / 2, 0, side_face_center_z), normal=(1, 0, 0)))
hole_x = THROUGH_HOLE_OFFSET_X - BLOCK_LENGTH / 2
hole_y = THROUGH_HOLE_OFFSET_Y - BLOCK_WIDTH / 2
s3d.hole(part, THROUGH_HOLE_DIAMETER, on=(hole_x, hole_y))