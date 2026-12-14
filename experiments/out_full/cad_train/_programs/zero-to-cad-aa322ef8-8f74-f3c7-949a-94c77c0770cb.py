import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 6.0
CENTRAL_POCKET_SIZE = 30.0
CENTRAL_POCKET_DEPTH = 5.0
CHAMFER_SIZE = 0.5

cross = s3d.box("cross_x", ARM_LENGTH, ARM_WIDTH, THICKNESS)
other_arm = s3d.box("cross_y", ARM_WIDTH, ARM_LENGTH, THICKNESS)
s3d.join(cross, other_arm)
usable_len = ARM_LENGTH - 2 * ARM_WIDTH
rib_count = int(usable_len // RIB_SPACING)
start_offset = -usable_len / 2 + ARM_WIDTH + RIB_SPACING / 2
rib_centres = start_offset + (rib_count - 1) * RIB_SPACING / 2
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_centres, z=THICKNESS - RIB_HEIGHT / 2)
x_rib_cutter = s3d.box("x_rib_cutter", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
x_rib_cutter = s3d.at(x_rib_cutter, on=rib_frames)
s3d.cut(cross, x_rib_cutter)
y_rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(y=rib_centres, z=THICKNESS - RIB_HEIGHT / 2)
y_rib_cutter = s3d.box("y_rib_cutter", RIB_HEIGHT, RIB_WIDTH, RIB_HEIGHT)
y_rib_cutter = s3d.at(y_rib_cutter, on=y_rib_frames)
s3d.cut(cross, y_rib_cutter)
s3d.pocket(cross, s3d.rect(CENTRAL_POCKET_SIZE, CENTRAL_POCKET_SIZE), depth=CENTRAL_POCKET_DEPTH, on=cross.face("top"))
s3d.chamfer(cross, CHAMFER_SIZE, edges="top")