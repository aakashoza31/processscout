import sand3d as s3d
import math

DEPTH = 8.0
THICKNESS = 8.0
CHAMFER = 0.8
BACK_WIDTH = 80.0
BACK_HEIGHT = 50.0
FRONT_WIDTH = 80.0
FRONT_HEIGHT = 30.0
FRONT_ANGLE = 10.0
FRONT_HEIGHT_OFFSET = 0.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 5.0
RIM_CHAMFER = 1.0
HOLE_DIAMETER = 4.5
HEAD_DIAMETER = 8.6
HEAD_ANGLE = 90
HOLE_SPACING = 60.0

back_plane = s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1))
front_plane = s3d.Frame((0, DEPTH, FRONT_HEIGHT_OFFSET), normal=(0, -math.cos(math.radians(FRONT_ANGLE)), -math.sin(math.radians(FRONT_ANGLE))), up=(0, 0, 1))
body = s3d.loft("WallMountBearingSeat",
    s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=back_plane),
    s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=front_plane))
s3d.chamfer(body, CHAMFER, edges="all", angle=20.0)
front = s3d.Frame((0, DEPTH, FRONT_HEIGHT_OFFSET), normal=(0, math.cos(math.radians(FRONT_ANGLE)), math.sin(math.radians(FRONT_ANGLE))), up=(0, -math.sin(math.radians(FRONT_ANGLE)), math.cos(math.radians(FRONT_ANGLE))))
s3d.hole(body, BEARING_DIAMETER, depth=BEARING_DEPTH, on=front)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING, on=front))