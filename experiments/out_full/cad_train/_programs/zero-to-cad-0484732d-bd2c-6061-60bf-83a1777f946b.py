import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 8.0
ARM_WIDTH = 20.0
ARM_LENGTH = 60.0
ARM_THICKNESS = 6.0
OVERLAP = 0.5
GUSSET_THICKNESS = 4.0
HOLE_CLEARANCE = 7.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_DEPTH = 2.5
FILLET_RADIUS = 1.0
HOLE_SPACING = 30.0

offset = BASE_DIAMETER / 2 - ARM_THICKNESS / 2 + OVERLAP
base = s3d.cylinder("Bracket", BASE_DIAMETER, BASE_THICKNESS)
arm = s3d.at(s3d.box("Arm", ARM_THICKNESS, ARM_WIDTH, ARM_LENGTH), x=offset, z=BASE_THICKNESS)
s3d.fillet(arm, FILLET_RADIUS, edges="top")
s3d.join(base, arm)
gxz = s3d.Frame((offset - ARM_THICKNESS / 2, ARM_WIDTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1))
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (-GUSSET_THICKNESS, 0), (-GUSSET_THICKNESS, GUSSET_THICKNESS)]), ARM_THICKNESS, on=gxz)
s3d.join(base, gusset)