import sand3d as s3d
import math

RADIUS = 1.5
EXTRUDE_DEPTH = 1.0
CHAMFER_WIDTH = 0.5
SIDE_COUNT = 8

shape = s3d.extrude("OctagonalChamfer", s3d.polygon(SIDE_COUNT, RADIUS * 2), EXTRUDE_DEPTH)
s3d.chamfer(shape, CHAMFER_WIDTH, edges="top")
s3d.at(shape, z=0.0)