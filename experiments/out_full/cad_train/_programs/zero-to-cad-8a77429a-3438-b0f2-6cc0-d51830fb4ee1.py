import sand3d as s3d

OUTER_DIAMETER = 80.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
PLATE_THICKNESS = 8.0
SHELL_THICKNESS = 2.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 5.0
CHAMFER_SIZE = 0.5

base = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
cavity = s3d.at(s3d.cylinder("Cavity tool", OUTER_DIAMETER - 2 * SHELL_THICKNESS, PLATE_THICKNESS - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH - SHELL_THICKNESS + 1, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib = s3d.at(s3d.tube("Raised annular rib", OUTER_DIAMETER, OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=45)