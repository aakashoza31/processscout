import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
OFFSET_LENGTH = 30.0
OFFSET_WIDTH = 20.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 6.0
RIB_DEPTH = 4.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_X = 15.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
CHAMFER_SIZE = 1.0

outline = s3d.poly([(0, 0), (ARM_LENGTH, 0), (ARM_LENGTH, ARM_WIDTH), (ARM_LENGTH - OFFSET_LENGTH, ARM_WIDTH), (ARM_LENGTH - OFFSET_LENGTH, ARM_WIDTH + OFFSET_WIDTH), (0, ARM_WIDTH + OFFSET_WIDTH)])
base = s3d.extrude("Part", outline, ARM_THICKNESS)
pocket_center_x = ARM_LENGTH * 0.35
pocket = s3d.at(s3d.box("Pocket", POCKET_WIDTH, POCKET_HEIGHT, ARM_THICKNESS + 2 * CHAMFER_SIZE), x=pocket_center_x, y=ARM_WIDTH + OFFSET_WIDTH - POCKET_HEIGHT / 2 + CHAMFER_SIZE, z=-CHAMFER_SIZE)
s3d.cut(base, pocket)
rib_center_x = ARM_LENGTH / 2
rib_center_y = (ARM_WIDTH + OFFSET_WIDTH) / 2
rib_profile = s3d.poly([(0, 0), (RIB_THICKNESS, 0), (0, RIB_HEIGHT)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_DEPTH), x=rib_center_x, y=rib_center_y, z=-RIB_DEPTH)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=(HOLE_OFFSET_X, (ARM_WIDTH + OFFSET_WIDTH) / 2))
s3d.chamfer(base, CHAMFER_SIZE)
s3d.at(base, x=-ARM_LENGTH/2, y=-(ARM_WIDTH+OFFSET_WIDTH)/2)