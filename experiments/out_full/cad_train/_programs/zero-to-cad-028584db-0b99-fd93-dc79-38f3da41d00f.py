import sand3d as s3d
import math

OUTER_SIZE = 50.0
SHELL_THICKNESS = 8.0
HEX_FLAT_TO_FLAT = 20.0
HEX_DEPTH = 15.0
CHAMFER_DISTANCE = 2.0
HALF = OUTER_SIZE / 2
HEX_RADIUS = HEX_FLAT_TO_FLAT / math.sqrt(3)

outline = s3d.poly([
    (-HALF + CHAMFER_DISTANCE, -HALF),
    (HALF - CHAMFER_DISTANCE, -HALF),
    (HALF, -HALF + CHAMFER_DISTANCE),
    (HALF, -CHAMFER_DISTANCE),
    (HALF, 0),
    s3d.arc(center=(HALF / 2, HALF / 2), r=math.sqrt(2) * HALF / 2, start=-45, end=135),
    (-HALF, HALF - CHAMFER_DISTANCE),
    (-HALF, -HALF + CHAMFER_DISTANCE),
])
body = s3d.extrude("Body", outline, SHELL_THICKNESS)
body = s3d.at(body, x=-(math.sqrt(2) - 1) * HALF / 2, y=-(math.sqrt(2) - 1) * HALF / 2)
cutter = s3d.extrude("HexCutter", s3d.polygon(6, 2 * HEX_RADIUS), SHELL_THICKNESS + 2)
cutter = s3d.at(cutter, x=-(math.sqrt(2) - 1) * HALF / 2, y=-(math.sqrt(2) - 1) * HALF / 2, z=-1)
cutter = s3d.chamfer(cutter, CHAMFER_DISTANCE, edges="side")
s3d.cut(body, cutter)