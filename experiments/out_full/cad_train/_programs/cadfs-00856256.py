import sand3d as s3d
import math

SIDE_COUNT = 18
INNER_APOTHEM = 27.5
OUTER_APOTHEM = 32.5
EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 10
CHAMFER_WIDTH = 1

outer = s3d.extrude("outer", s3d.polygon(SIDE_COUNT, 2 * OUTER_APOTHEM / math.cos(math.pi / SIDE_COUNT)), EXTRUDE_DEPTH)
inner_tool = s3d.extrude("inner_tool", s3d.polygon(SIDE_COUNT, 2 * INNER_APOTHEM / math.cos(math.pi / SIDE_COUNT)), EXTRUDE_DEPTH)
s3d.cut(outer, inner_tool)
s3d.at(outer, z=0, rz=10)
s3d.chamfer(outer, CHAMFER_WIDTH, edges="top bottom")