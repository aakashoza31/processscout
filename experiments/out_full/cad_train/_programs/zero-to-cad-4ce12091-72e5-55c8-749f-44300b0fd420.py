import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
PIVOT_DIAMETER = 8.0
PIVOT_BOSS_LENGTH = 5.0
LATTICE_PITCH = 5.0
LATTICE_THICKNESS = 1.5
HOLE_DIAMETER = 2.0
HOLE_SPACING = 10.0
CHAMFER_DISTANCE = 0.4

arm = s3d.extrude("Arm", s3d.rect(ARM_THICKNESS, ARM_WIDTH, chamfer=CHAMFER_DISTANCE), ARM_LENGTH)
arm = s3d.transform(arm, ry=90, x=-ARM_LENGTH/2, z=ARM_THICKNESS/2)
s3d.hole(arm, PIVOT_DIAMETER, on=s3d.Frame((0, 0, ARM_THICKNESS/2), normal=(1,0,0)))
s3d.hole(arm, LATTICE_THICKNESS, on=[s3d.Frame((0, y, z), normal=(1,0,0)) for y in (-5.0, 0.0, 5.0) for z in (0.0, 5.0)])
s3d.hole(arm, HOLE_DIAMETER, on=[s3d.Frame((0, y, ARM_THICKNESS/2)) for y in (-30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0)])