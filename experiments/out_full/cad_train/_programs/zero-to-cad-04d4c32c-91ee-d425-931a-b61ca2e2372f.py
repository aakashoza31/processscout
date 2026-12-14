import sand3d as s3d
import math

SQUARE_SIZE = 80.0
LEG_LENGTH = 60.0
LEG_WIDTH = 20.0
ELBOW_THICKNESS = 20.0
TAPER_DEG = 5.0
WALL_THICKNESS = 5.0
FILLET_INNER = 3.0
CHAMFER_DIST = 1.0
HOLE_DIA = 8.0
COUNTERBORE_DIA = 12.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
POCKET_W = 8.0
POCKET_H = 6.0
POCKET_DEPTH = 3.0

half_square = SQUARE_SIZE / 2
outer = s3d.poly([(-half_square, -half_square), (half_square, -half_square), (half_square, -LEG_WIDTH), (-LEG_WIDTH, -LEG_WIDTH), (-LEG_WIDTH, half_square), (-half_square, half_square)])
solid = s3d.extrude("Elbow", outer, ELBOW_THICKNESS, taper=TAPER_DEG)
inner = s3d.poly([(-half_square + WALL_THICKNESS, -half_square + WALL_THICKNESS), (half_square - WALL_THICKNESS, -half_square + WALL_THICKNESS), (half_square - WALL_THICKNESS, -LEG_WIDTH - WALL_THICKNESS), (-LEG_WIDTH - WALL_THICKNESS, -LEG_WIDTH - WALL_THICKNESS), (-LEG_WIDTH - WALL_THICKNESS, half_square - WALL_THICKNESS), (-half_square + WALL_THICKNESS, half_square - WALL_THICKNESS)])
cavity = s3d.at(s3d.extrude("Interior", inner, ELBOW_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(solid, cavity)
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, ELBOW_THICKNESS), y=-LEG_LENGTH / 4)
s3d.cut(solid, slot)
pocket = s3d.at(s3d.box("Pocket", POCKET_W, POCKET_H, POCKET_DEPTH), x=-LEG_LENGTH / 3)
s3d.cut(solid, pocket)
s3d.hole(solid, HOLE_DIA, on=s3d.Frame((-half_square, 0, ELBOW_THICKNESS / 2), normal=(1, 0, 0)))
s3d.hole(solid, COUNTERBORE_DIA, on=s3d.Frame((-half_square, 0, ELBOW_THICKNESS / 2), normal=(1, 0, 0)))
s3d.hole(solid, HOLE_DIA, on=s3d.Frame((0, -half_square, ELBOW_THICKNESS / 2), normal=(0, 1, 0)))