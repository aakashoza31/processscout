import sand3d as s3d
import math
OUTER_DIAMETER = 80
CAP_HEIGHT = 20
WALL_THICKNESS = 5
DOVETAIL_WIDTH = 30
DOVETAIL_DEPTH = 4
DOVETAIL_ANGLE = 30
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 60
RIB_RADIUS = 10
RIB_HEIGHT = 4

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top bottom", angle=DOVETAIL_ANGLE)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(cap, cavity)
notch = s3d.box("dovetail cut", DOVETAIL_DEPTH, DOVETAIL_WIDTH, CAP_HEIGHT)
s3d.at(notch, x=OUTER_DIAMETER / 2 - DOVETAIL_DEPTH / 2)
s3d.cut(cap, notch)
holes = s3d.cylinder("mount holes", MOUNT_HOLE_DIAMETER, CAP_HEIGHT + RIB_HEIGHT + 2 * WALL_THICKNESS)
s3d.cut(cap, s3d.at(holes, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING)))
rib = s3d.cylinder("rib", 2 * RIB_RADIUS, RIB_HEIGHT)
s3d.at(rib, z=CAP_HEIGHT)
s3d.join(cap, rib)