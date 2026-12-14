import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SHOULDER_LENGTH = 20.0
SHOULDER_EXTRA_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_MARGIN = 15.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
CHAMFER_DIST = 1.0

arm = s3d.at(s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), x=-SHOULDER_LENGTH / 2, z=RIB_HEIGHT)
shoulder = s3d.at(s3d.box("Shoulder", SHOULDER_LENGTH, ARM_WIDTH, ARM_THICKNESS + SHOULDER_EXTRA_THICKNESS), x=ARM_LENGTH / 2, z=RIB_HEIGHT)
s3d.join(arm, shoulder)
rib_count = int((ARM_LENGTH - RIB_SPACING) / RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), x=-SHOULDER_LENGTH / 2 - RIB_SPACING / 2, z=0)
s3d.join(arm, ribs)
hole_start = -ARM_LENGTH / 2 + HOLE_MARGIN - SHOULDER_LENGTH / 2
hole_end = ARM_LENGTH / 2 - HOLE_MARGIN - SHOULDER_LENGTH / 2
hole_count = int((hole_end - hole_start) / HOLE_SPACING) + 1
hole_x = [hole_start + index * HOLE_SPACING for index in range(hole_count)]
mount_x = ARM_LENGTH / 2
mount_y = ARM_WIDTH / 4
s3d.hole(arm, HOLE_DIAMETER, on=[s3d.Frame((x, 0, RIB_HEIGHT)) for x in hole_x])
s3d.hole(arm, HOLE_DIAMETER, on=[s3d.Frame((mount_x, mount_y, RIB_HEIGHT)), s3d.Frame((mount_x, -mount_y, RIB_HEIGHT))])