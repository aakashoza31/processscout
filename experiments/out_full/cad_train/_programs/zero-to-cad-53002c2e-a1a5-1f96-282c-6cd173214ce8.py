import sand3d as s3d
import math

BASE_DIAMETER = 40.0
GRIP_DIAMETER = 60.0
BASE_HEIGHT = 15.0
GRIP_HEIGHT = 10.0
RIB_WIDTH = 4.0
RIB_DEPTH = 5.0
RIB_COUNT = 8
OUTER_FILLET_RADIUS = 2.0

base = s3d.cylinder("Result", BASE_DIAMETER, BASE_HEIGHT)
grip = s3d.at(s3d.cylinder("Grip", GRIP_DIAMETER, GRIP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, grip)
s3d.soften(base, OUTER_FILLET_RADIUS, angle=28.65)
rib = s3d.at(s3d.box("Grip rib", RIB_WIDTH, RIB_DEPTH, GRIP_HEIGHT), z=BASE_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, GRIP_DIAMETER / 2, start=90))
s3d.join(base, ribs)