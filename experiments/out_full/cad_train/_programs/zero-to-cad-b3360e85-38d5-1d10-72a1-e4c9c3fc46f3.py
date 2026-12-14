import sand3d as s3d
ARM_LENGTH = 70
ARM_WIDTH = 20
ARM_HEIGHT = 12
SHOULDER_LENGTH = 20
SHOULDER_WIDTH = 30
MOUNT_HOLE_DIA = 6
CHAMFER_DIST = 0.5
arm = s3d.box("Arm", ARM_WIDTH, ARM_HEIGHT, ARM_LENGTH)
shoulder = s3d.extrude("Shoulder", s3d.poly([(-ARM_WIDTH / 2, -ARM_HEIGHT / 2), (ARM_WIDTH / 2, -ARM_HEIGHT / 2), (SHOULDER_WIDTH / 2, ARM_HEIGHT / 2), (-SHOULDER_WIDTH / 2, ARM_HEIGHT / 2)]), SHOULDER_LENGTH, taper=0)
s3d.at(shoulder, z=ARM_LENGTH)
s3d.join(arm, shoulder)
s3d.hole(arm, MOUNT_HOLE_DIA)
s3d.chamfer(arm, CHAMFER_DIST, edges="top")