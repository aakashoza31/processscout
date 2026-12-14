import sand3d as s3d

TROUGH_LENGTH = 80.0
TROUGH_WIDTH = 50.0
TROUGH_DEPTH = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 1.0

inner = s3d.extrude("interior", s3d.rect(TROUGH_LENGTH - 2 * WALL_THICKNESS, TROUGH_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), TROUGH_DEPTH + WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
trough = s3d.extrude("trough", s3d.rect(TROUGH_LENGTH, TROUGH_WIDTH, chamfer=CHAMFER_SIZE), TROUGH_DEPTH)
s3d.cut(trough, inner)
rib = s3d.extrude("rib", s3d.rect(TROUGH_LENGTH, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
s3d.join(trough, rib)
s3d.hole(trough, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.at(trough, z=0)