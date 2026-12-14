import sand3d as s3d
import math

RAIL_WIDTH = 60.0
RAIL_HEIGHT = 20.0
RAIL_LENGTH = 80.0
WALL_THICKNESS = 2.0
BASE_FILLET = 1.0
MOUNT_HOLE_D = 5.0
CSINK_D = 8.0
CSK_ANGLE = 45.0

rail = s3d.extrude("Rail", s3d.poly([(-30, -10), (-30, 10), (-28, 10), (-28, -8), (28, -8), (28, 10), (30, 10), (30, -10)], fillet=BASE_FILLET), RAIL_LENGTH)
s3d.hole(rail, MOUNT_HOLE_D, on=s3d.Frame((30, 0, RAIL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)), csk=(CSINK_D, CSK_ANGLE))