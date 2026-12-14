import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 10
CHAMFER_SIZE = 2
HOLE_DIAMETER = 6
HOLE_SPACING = 25
HOLE_OFFSET = 15

arm = s3d.extrude("Swept arm", s3d.poly([(-45, -12.5), (35, -12.5), (35, -7.5), (45, -7.5), (45, 12.5), (35, 12.5), (35, -2.5), (-45, -2.5)]), 20)
s3d.chamfer(arm, CHAMFER_SIZE)