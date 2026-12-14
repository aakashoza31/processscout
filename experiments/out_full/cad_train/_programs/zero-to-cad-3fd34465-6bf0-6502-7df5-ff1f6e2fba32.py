import sand3d as s3d
import math
LENGTH = 80
WIDTH = 50
THICKNESS = 10
HINGE_LEAF_LENGTH = 30
HINGE_LEAF_WIDTH = 10
HINGE_LEAF_THICKNESS = 6
POCKET_WIDTH = 40
POCKET_HEIGHT = 30
POCKET_DEPTH = 8
SHELL_THICKNESS = 1.5
PIN_DIAMETER = 3
COUNTERSINK_DIAMETER = 6
COUNTERSINK_ANGLE = 82
HOLE_SPACING = 25
CHAMFER_SIZE = 0.5
base = s3d.at(s3d.box("base", LENGTH, WIDTH, THICKNESS), x=-HINGE_LEAF_LENGTH / 2)
leaf = s3d.at(s3d.box("hinge leaf", HINGE_LEAF_LENGTH, HINGE_LEAF_WIDTH, HINGE_LEAF_THICKNESS), x=LENGTH / 2, z=(THICKNESS - HINGE_LEAF_THICKNESS) / 2)
s3d.join(base, leaf)
pocket_floor_z = THICKNESS / 2 - POCKET_DEPTH + SHELL_THICKNESS
pocket_ceiling_z = THICKNESS / 2 - SHELL_THICKNESS
pocket_inner_depth = pocket_ceiling_z - pocket_floor_z
cavity = s3d.at(s3d.box("pocket cavity", POCKET_WIDTH - 2 * SHELL_THICKNESS, POCKET_HEIGHT - 2 * SHELL_THICKNESS, pocket_inner_depth), x=-HINGE_LEAF_LENGTH / 2, z=pocket_floor_z + THICKNESS / 2)
s3d.cut(base, cavity)
s3d.hole(base, PIN_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.grid(1, 3, 0, HOLE_SPACING).move(x=-HINGE_LEAF_LENGTH / 2))
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)
