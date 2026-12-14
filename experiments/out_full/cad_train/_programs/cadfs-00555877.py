import sand3d as s3d
ARM_LENGTH = 50
ARM_WIDTH = 25
PART_DEPTH = 25
HOLE_RADIUS = 2
HOLE_DEPTH = PART_DEPTH
HOLE_X_1 = 5.5
HOLE_X_2 = 19.71
HOLE_Y_1 = 5.5
HOLE_Y_2 = 19.5
part = s3d.extrude("L_prism", s3d.poly([(0, 0), (ARM_LENGTH, 0), (ARM_LENGTH, ARM_WIDTH), (ARM_WIDTH, ARM_WIDTH), (ARM_WIDTH, ARM_LENGTH), (0, ARM_LENGTH)]), PART_DEPTH)
part = s3d.transform(part, x=-ARM_LENGTH/2, y=-ARM_LENGTH/2)
s3d.hole(part, 2*HOLE_RADIUS, on=s3d.Frame((HOLE_X_1-ARM_LENGTH/2, ARM_LENGTH/2, PART_DEPTH/2), normal=(0,1,0)), depth=HOLE_DEPTH)
s3d.hole(part, 2*HOLE_RADIUS, on=s3d.Frame((HOLE_X_2-ARM_LENGTH/2, ARM_LENGTH/2, PART_DEPTH/2), normal=(0,1,0)), depth=HOLE_DEPTH)
s3d.hole(part, 2*HOLE_RADIUS, on=s3d.Frame((ARM_LENGTH/2, HOLE_Y_1-ARM_LENGTH/2, PART_DEPTH/2), normal=(1,0,0)), depth=HOLE_DEPTH)
s3d.hole(part, 2*HOLE_RADIUS, on=s3d.Frame((ARM_LENGTH/2, HOLE_Y_2-ARM_LENGTH/2, PART_DEPTH/2), normal=(1,0,0)), depth=HOLE_DEPTH)