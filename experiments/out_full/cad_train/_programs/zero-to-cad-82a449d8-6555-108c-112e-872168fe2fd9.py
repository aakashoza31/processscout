import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
FLANGE_WIDTH = 30.0
FLANGE_LENGTH = 60.0
CHAMFER_DIST = 1.0
DOWEL_DIAMETER = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
NUM_MOUNT_HOLES = 2
base = s3d.extrude("parametric_part", s3d.poly([(-ARM_LENGTH/2, -25), (ARM_LENGTH/2, -25), (ARM_LENGTH/2, -5), (FLANGE_LENGTH/2, 25), (-FLANGE_LENGTH/2, 25), (-ARM_LENGTH/2, -5)]), THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, angle=1.0)
s3d.hole(base, DOWEL_DIAMETER, on=s3d.Frame((0, -15, 0)))
s3d.hole(base, DOWEL_DIAMETER, depth=THICKNESS + 2*THICKNESS, on=[s3d.Frame((-FLANGE_LENGTH/6, 25, THICKNESS/2), normal=(0, 1, 0)), s3d.Frame((FLANGE_LENGTH/6, 25, THICKNESS/2), normal=(0, 1, 0))])
