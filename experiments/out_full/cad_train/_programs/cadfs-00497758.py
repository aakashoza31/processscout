import sand3d as s3d
import math

MAIN_RADIUS = 3.97
EXTENSION_RADIUS = 3.175
HOLE_RADIUS = 1.397
MAIN_LENGTH = 85.3948
EXTENSION_LENGTH = 11.43
HOLE_SPACING = 25.38
HOLE_CUT_DEPTH = 25.4
CHAMFER_WIDTH = 0.508

shaft = s3d.cylinder("Main shaft", MAIN_RADIUS * 2, MAIN_LENGTH)
extension = s3d.at(s3d.cylinder("End extension", EXTENSION_RADIUS * 2, EXTENSION_LENGTH), z=MAIN_LENGTH)
s3d.hole(shaft, HOLE_RADIUS * 2, depth=HOLE_CUT_DEPTH, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)))
s3d.hole(shaft, HOLE_RADIUS * 2, depth=HOLE_CUT_DEPTH, on=s3d.Frame((0, 0, HOLE_SPACING), normal=(1, 0, 0)))
s3d.chamfer(shaft, CHAMFER_WIDTH, angle=30)
s3d.chamfer(extension, CHAMFER_WIDTH, angle=30)