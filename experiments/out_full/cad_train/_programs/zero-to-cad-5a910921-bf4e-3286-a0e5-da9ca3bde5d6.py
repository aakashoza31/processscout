import sand3d as s3d

OUTER_SIZE = 80.0
COLLAR_HEIGHT = 30.0
SHELL_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_SPACING = 12.0
RIB_DEPTH = 3.0

NUM_RIBS = int((OUTER_SIZE - 2 * SHELL_THICKNESS) // RIB_SPACING) + 1
CAVITY_SIZE = OUTER_SIZE - 2 * SHELL_THICKNESS
RIB_CENTER = OUTER_SIZE / 2 + RIB_DEPTH / 2
RIB_Z = COLLAR_HEIGHT / 2

collar = s3d.box("Collar", OUTER_SIZE, OUTER_SIZE, COLLAR_HEIGHT)
cavity = s3d.at(s3d.box("Cavity cutter", CAVITY_SIZE, CAVITY_SIZE, COLLAR_HEIGHT + SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(collar, cavity)

frames_x = s3d.grid(NUM_RIBS, 1, RIB_SPACING, on=s3d.Frame((RIB_CENTER, 0, RIB_Z)).turn(rz=90))
frames_y = s3d.grid(NUM_RIBS, 1, RIB_SPACING, on=s3d.Frame((0, RIB_CENTER, RIB_Z)))
frames_nx = s3d.grid(NUM_RIBS, 1, RIB_SPACING, on=s3d.Frame((-RIB_CENTER, 0, RIB_Z)).turn(rz=90))
frames_ny = s3d.grid(NUM_RIBS, 1, RIB_SPACING, on=s3d.Frame((0, -RIB_CENTER, RIB_Z)).turn(rz=180))
ribs_x = s3d.at(s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH), on=frames_x)
ribs_y = s3d.at(s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH), on=frames_y)
ribs_nx = s3d.at(s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH), on=frames_nx)
ribs_ny = s3d.at(s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH), on=frames_ny)
s3d.join(collar, ribs_x, ribs_y, ribs_nx, ribs_ny)
