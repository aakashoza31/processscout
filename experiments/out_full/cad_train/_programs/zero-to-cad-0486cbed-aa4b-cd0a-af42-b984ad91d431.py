import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
LEG_WIDTH = 30.0
LEG_THICKNESS = 10.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 6.0
THROUGH_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 25.0
CHAMFER = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0

profile = s3d.poly([(0, 0), (LEG_WIDTH, 0), (LEG_WIDTH, LEG_THICKNESS), (LEG_WIDTH - ARM_THICKNESS, LEG_THICKNESS), (LEG_WIDTH - ARM_THICKNESS, ARM_WIDTH), (0, ARM_WIDTH)])
arm = s3d.extrude("Arm", profile, ARM_LENGTH)
arm = s3d.at(arm, rx=90, rz=90, x=-ARM_LENGTH / 2, y=-LEG_WIDTH / 2)
s3d.chamfer(arm, CHAMFER)
profile_area = LEG_WIDTH * ARM_WIDTH - ARM_THICKNESS * (ARM_WIDTH - LEG_THICKNESS)
hole_y = (LEG_WIDTH * ARM_WIDTH * (LEG_WIDTH / 2) - ARM_THICKNESS * (ARM_WIDTH - LEG_THICKNESS) * (LEG_WIDTH - ARM_THICKNESS / 2)) / profile_area - LEG_WIDTH / 2
hole_z = (LEG_WIDTH * ARM_WIDTH * (ARM_WIDTH / 2) - ARM_THICKNESS * (ARM_WIDTH - LEG_THICKNESS) * ((ARM_WIDTH + LEG_THICKNESS) / 2)) / profile_area
end_frame = s3d.Frame((-ARM_LENGTH / 2, hole_y, hole_z), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(arm, THROUGH_HOLE_DIA, on=end_frame)
s3d.hole(arm, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH, on=end_frame)
mount_frame = s3d.Frame((0, LEG_WIDTH / 2, LEG_THICKNESS / 2), normal=(0, 1, 0), up=(1, 0, 0))
s3d.hole(arm, MOUNT_HOLE_DIA, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING, on=mount_frame))
s3d.pocket(arm, s3d.rect(RIB_WIDTH * 3, RIB_WIDTH * 3), depth=RIB_HEIGHT, on=s3d.Frame((0, (LEG_WIDTH - ARM_THICKNESS) / 2 - LEG_WIDTH / 2, ARM_WIDTH), normal=(0, 0, 1)))