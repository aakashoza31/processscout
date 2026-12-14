import sand3d as s3d

ARM_LENGTH = 70.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 8.0
BASE_PLATE_WIDTH = 30.0
BASE_PLATE_THICKNESS = 8.0
SHELL_THICKNESS = 1.0
HOLE_DIAMETER = 4.0
NUM_HOLES = 4
EDGE_CLEARANCE = 5.0
CUTOUT_DIAMETER = 12.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 8.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 0.5

base = s3d.at(s3d.box("base", BASE_PLATE_WIDTH, ARM_THICKNESS, BASE_PLATE_THICKNESS), x=-35, y=5.5)
arm = s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), x=15, y=-2)
part = s3d.join(base, arm)
inner_base = s3d.at(s3d.box("inner base", BASE_PLATE_WIDTH - 2 * SHELL_THICKNESS, ARM_THICKNESS - 2 * SHELL_THICKNESS, BASE_PLATE_THICKNESS - 2 * SHELL_THICKNESS), x=-35, y=5.5, z=SHELL_THICKNESS)
inner_arm = s3d.at(s3d.box("inner arm", ARM_LENGTH - 2 * SHELL_THICKNESS, ARM_WIDTH - 2 * SHELL_THICKNESS, ARM_THICKNESS - 2 * SHELL_THICKNESS), x=15, y=-2, z=SHELL_THICKNESS)
void = s3d.join(inner_base, inner_arm)
s3d.cut(part, void)
s3d.hole(part, CUTOUT_DIAMETER, depth=BASE_PLATE_THICKNESS / 2 + SHELL_THICKNESS, on=s3d.Frame((-27.5, 5.5, 0), normal=(0, 0, -1)))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, ARM_THICKNESS), on=s3d.grid(2, 1, RIB_SPACING).move(x=-10, y=-2))
s3d.join(part, ribs)
holes = s3d.grid(NUM_HOLES, 1, (ARM_LENGTH - 2 * EDGE_CLEARANCE) / (NUM_HOLES - 1)).move(x=-15, y=-2.5)
s3d.hole(part, HOLE_DIAMETER, on=holes)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top", angle=1)