import sand3d as s3d
import math

VERTICAL_LEG_LENGTH = 60.0
HORIZONTAL_LEG_LENGTH = 40.0
LEG_WIDTH = 20.0
PLATE_THICKNESS = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
EDGE_CLEARANCE = PLATE_THICKNESS
CHAMFER_DISTANCE = 0.8

available_length = HORIZONTAL_LEG_LENGTH - 2 * EDGE_CLEARANCE
num_holes = max(int(math.floor(available_length / HOLE_SPACING)), 0)
profile = s3d.poly([(-14, -24), (6, -24), (6, -16), (14, -16), (14, 24), (-6, 24), (-6, -16), (-14, -16)])
part = s3d.extrude("L_profile", profile, PLATE_THICKNESS)
s3d.chamfer(part, CHAMFER_DISTANCE)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((14, -10, 4), normal=(1, 0, 0)), s3d.Frame((14, 2, 4), normal=(1, 0, 0))])