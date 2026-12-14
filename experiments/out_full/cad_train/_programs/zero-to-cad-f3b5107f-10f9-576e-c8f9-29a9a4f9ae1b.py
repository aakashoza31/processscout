import sand3d as s3d
ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 6
BASE_WIDTH = 30
BASE_HEIGHT = 12
GUSSET_HEIGHT = 15
GUSSET_THICKNESS = 4
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 20
FILLET_RADIUS = 2
CHAMFER_DIST = 0.5
base = s3d.box("Base", BASE_WIDTH, ARM_WIDTH, BASE_HEIGHT)
s3d.at(base, x=-(BASE_WIDTH + ARM_LENGTH) / 2)
arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.at(arm, x=BASE_WIDTH / 2 + ARM_LENGTH / 2 - (BASE_WIDTH + ARM_LENGTH) / 2, z=(BASE_HEIGHT - ARM_THICKNESS) / 2)
s3d.join(base, arm)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
frame = s3d.Frame((-(BASE_WIDTH + ARM_LENGTH) / 2, -ARM_WIDTH / 2, BASE_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (ARM_WIDTH, 0), (0, GUSSET_HEIGHT)]), GUSSET_THICKNESS, on=frame)
s3d.join(base, gusset)