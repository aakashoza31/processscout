import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 3
HEIGHT = 50
POCKET_WIDTH = 20
POCKET_HEIGHT = 25
POCKET_DEPTH = 8
SCREW_HOLE_DIA = 5
COUNTERSINK_DIA = 8
COUNTERSINK_ANGLE = 90
CHAMFER_SIZE = 0.5
RIB_WIDTH = 10
RIB_HEIGHT = 15
RIB_THICKNESS = 1.5

X_SHIFT = -2.125
part = s3d.at(s3d.cylinder("part", 2 * OUTER_RADIUS, HEIGHT), x=X_SHIFT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), x=X_SHIFT, z=WALL_THICKNESS)
s3d.cut(part, cavity)
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=OUTER_RADIUS - WALL_THICKNESS - POCKET_DEPTH / 2 + X_SHIFT, z=(HEIGHT - POCKET_HEIGHT) / 2)
s3d.cut(part, pocket)
hole_face = s3d.Frame((OUTER_RADIUS - WALL_THICKNESS - POCKET_DEPTH + X_SHIFT, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(part, SCREW_HOLE_DIA, on=hole_face, depth=2 * WALL_THICKNESS, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=OUTER_RADIUS - RIB_THICKNESS / 2 + X_SHIFT, z=HEIGHT / 4)
s3d.join(part, rib)
s3d.chamfer(part, CHAMFER_SIZE, edges="top", angle=45)