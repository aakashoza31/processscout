import sand3d as s3d
import math
OUTER_FLAT_TO_FLAT = 60.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 80.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET_FROM_END = 15.0
HOLE_ROW_SPACING = 30.0

outer = s3d.polygon(6, OUTER_FLAT_TO_FLAT)
inner = s3d.polygon(6, OUTER_FLAT_TO_FLAT - 2 * WALL_THICKNESS)
tube = s3d.extrude("HexagonalTube", outer, TUBE_LENGTH)
tube = s3d.cut(tube, s3d.extrude("inner", inner, TUBE_LENGTH))
tube = s3d.chamfer(tube, CHAMFER_DISTANCE, edges="all", angle=30)
Y_OFFSET = (OUTER_FLAT_TO_FLAT / 2) - WALL_THICKNESS - HOLE_DIAMETER / 2 - 2.0
Z1 = HOLE_OFFSET_FROM_END
Z2 = HOLE_OFFSET_FROM_END + HOLE_ROW_SPACING
for z in (Z1, Z2):
    s3d.hole(tube, HOLE_DIAMETER, depth=OUTER_FLAT_TO_FLAT + WALL_THICKNESS, on=[s3d.Frame((0, Y_OFFSET, z), normal=(1, 0, 0)), s3d.Frame((0, -Y_OFFSET, z), normal=(1, 0, 0))])