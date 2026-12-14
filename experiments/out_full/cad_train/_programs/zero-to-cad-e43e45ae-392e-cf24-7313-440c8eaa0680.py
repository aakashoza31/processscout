import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_HEIGHT = 10.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 6.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_DISTANCE = 20.0

part = s3d.cylinder("ParametricPart", 2 * BASE_RADIUS, BASE_HEIGHT)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(shaft, CHAMFER_SIZE, edges="top")
s3d.join(part, shaft)
s3d.hole(part, 2 * MOUNT_HOLE_RADIUS, on=s3d.ring(4, MOUNT_HOLE_DISTANCE))