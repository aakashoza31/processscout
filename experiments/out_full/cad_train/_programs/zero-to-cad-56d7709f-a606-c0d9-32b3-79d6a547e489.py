import sand3d as s3d

ARM_LENGTH = 50.0
ARM_WIDTH = 30.0
THICKNESS = 10.0
LATTICE_SPACING = 8.0
LATTICE_DIAMETER = 3.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 8.0
CHAMFER_DISTANCE = 0.5

cross = s3d.extrude("Cross", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
other = s3d.extrude("Other arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
s3d.join(cross, other)
s3d.hole(cross, LATTICE_DIAMETER, on=s3d.grid(6, 6, LATTICE_SPACING, LATTICE_SPACING).move(x=-1, y=-1))
side = s3d.at(s3d.cylinder("side hole tool", BLIND_HOLE_DIAMETER, BLIND_HOLE_DEPTH + 2), x=ARM_LENGTH / 2 - BLIND_HOLE_DEPTH + 3, y=0, z=THICKNESS / 2, ry=90)
s3d.cut(cross, side)
s3d.chamfer(cross, CHAMFER_DISTANCE, angle=1)