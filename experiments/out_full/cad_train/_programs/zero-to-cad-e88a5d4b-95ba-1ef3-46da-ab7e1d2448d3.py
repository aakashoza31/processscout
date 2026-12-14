import sand3d as s3d

MOLD_LENGTH = 80.0
MOLD_WIDTH = 50.0
MOLD_HEIGHT = 15.0
CAVITY_DEPTH = 10.0
CAVITY_WALL = 4.0
INTERIOR_FILLET = 1.5
OUTER_CHAMFER = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0

base = s3d.extrude("Mold", s3d.rect(MOLD_LENGTH, MOLD_WIDTH), MOLD_HEIGHT)
s3d.chamfer(base, OUTER_CHAMFER, edges="side", angle=45)
cavity = s3d.extrude("Cavity", s3d.rect(MOLD_LENGTH - 2 * CAVITY_WALL, MOLD_WIDTH - 2 * CAVITY_WALL, r=INTERIOR_FILLET), MOLD_HEIGHT)
s3d.cut(base, cavity)