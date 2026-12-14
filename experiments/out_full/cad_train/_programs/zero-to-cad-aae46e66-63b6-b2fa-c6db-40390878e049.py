import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 3.0
POCKET_DEPTH = 3.0
CHAMFER = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 12.0
RIB_THICKNESS = 2.0
RIB_LENGTH = LEG_WIDTH - 2.0
RIB_SPACING = 15.0

corner = s3d.box("Corner", LEG_LENGTH, LEG_WIDTH, THICKNESS)
other_leg = s3d.box("Other leg", LEG_WIDTH, LEG_LENGTH, THICKNESS)
corner = s3d.join(corner, other_leg)
s3d.chamfer(corner, CHAMFER, edges="side")

pocket = s3d.box("Pocket cutter", POCKET_DEPTH + THICKNESS, POCKET_LENGTH, POCKET_WIDTH)
pocket = s3d.at(pocket, x=LEG_LENGTH / 2 - POCKET_DEPTH + THICKNESS / 2, z=THICKNESS / 2)
corner = s3d.cut(corner, pocket)

x_frame = s3d.Frame((0, MOUNT_HOLE_OFFSET, THICKNESS / 2), normal=(1, 0, 0))
y_frame = s3d.Frame((MOUNT_HOLE_OFFSET, 0, THICKNESS / 2), normal=(0, 1, 0))
s3d.hole(corner, MOUNT_HOLE_DIA, depth=LEG_LENGTH + THICKNESS, on=x_frame)
s3d.hole(corner, MOUNT_HOLE_DIA, depth=LEG_LENGTH + THICKNESS, on=y_frame)

ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_LENGTH, RIB_THICKNESS), on=s3d.grid(5, 1, RIB_SPACING), z=THICKNESS)
s3d.join(corner, ribs)