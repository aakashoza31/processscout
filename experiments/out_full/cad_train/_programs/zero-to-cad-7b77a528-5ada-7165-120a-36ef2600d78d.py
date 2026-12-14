import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 70
WALL_THICKNESS = 5
SPACER_THICKNESS = 15
THREAD_DIAMETER = 20
CHAMFER_SIZE = 2
POCKET_WIDTH = 15
POCKET_DEPTH = 10
RELIEF_DIAMETER = 10
RELIEF_DEPTH = 5

OUTER_DIAMETER = 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)
INNER_FLAT_TO_FLAT = HEX_FLAT_TO_FLAT - 2 * WALL_THICKNESS
INNER_DIAMETER = 2 * INNER_FLAT_TO_FLAT / math.sqrt(3)

base = s3d.at(s3d.extrude("Hexagonal spacer", s3d.polygon(6, OUTER_DIAMETER), SPACER_THICKNESS), rz=30)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
cavity = s3d.at(s3d.extrude("Interior cavity", s3d.polygon(6, INNER_DIAMETER), SPACER_THICKNESS), rz=30, z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, THREAD_DIAMETER)
side_tool = s3d.box("Rectangular side pocket", POCKET_WIDTH, POCKET_DEPTH + WALL_THICKNESS, POCKET_DEPTH)
s3d.cut(base, s3d.at(side_tool, x=POCKET_DEPTH/2, y=OUTER_DIAMETER/2 - (POCKET_DEPTH+WALL_THICKNESS)/2, z=SPACER_THICKNESS/2))