import sand3d as s3d
ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 8
KEY_WIDTH = 6
KEY_DEPTH = 4
FILLET_RADIUS = 3
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 4
HOLE_OFFSET = 10
RIB_WIDTH = 6
RIB_HEIGHT = 3
RIB_SPACING = 15

rib_count = int(ARM_LENGTH / RIB_SPACING)
key_cutter_depth = KEY_DEPTH + ARM_THICKNESS
arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_SIZE, angle=45)
s3d.pocket(arm, s3d.rect(KEY_WIDTH, KEY_DEPTH), depth=key_cutter_depth, on=arm.face("+Y").move(y=ARM_THICKNESS / 2))
s3d.hole(arm, MOUNT_HOLE_DIA, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=ARM_THICKNESS)
s3d.join(arm, ribs)