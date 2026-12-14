import sand3d as s3d
import math

CLAMP_LENGTH = 80.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
RIB_LENGTH = 14.0
RIB_SPACING = 20.0
NUM_RIBS = 3
BOLT_CIRCLE_RADIUS = 25.0
BOLT_HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 6.0
CHAMFER_DISTANCE = 1.0

radius_inner = OUTER_DIAMETER / 2 - WALL_THICKNESS
tube = s3d.tube("tube", OUTER_DIAMETER, 2 * radius_inner, CLAMP_LENGTH)

def rib(z):
    return s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), x=radius_inner + RIB_HEIGHT / 2, z=z)

ribs = [rib(20.0), rib(40.0), rib(60.0)]
s3d.join(tube, ribs)
s3d.chamfer(tube, CHAMFER_DISTANCE, angle=math.degrees(0.5))