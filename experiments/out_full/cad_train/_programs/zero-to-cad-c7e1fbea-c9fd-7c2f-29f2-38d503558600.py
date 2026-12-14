import sand3d as s3d
import math

BASE_DIAMETER = 40.0
BASE_THICKNESS = 8.0
NECK_DIAMETER = 20.0
NECK_LENGTH = 30.0
HEAD_DIAMETER = 60.0
HEAD_THICKNESS = 12.0
NUT_CAPTURE_DIAMETER = 22.0
NUT_CAPTURE_DEPTH = 10.0
PCB_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 30.0
EDGE_CHAMFER = 1.0

base = s3d.cylinder("base", BASE_DIAMETER, BASE_THICKNESS)
neck = s3d.at(s3d.cylinder("neck", NECK_DIAMETER, NECK_LENGTH), z=BASE_THICKNESS)
body = s3d.join(base, neck)
head = s3d.at(s3d.cylinder("head", HEAD_DIAMETER, HEAD_THICKNESS), z=BASE_THICKNESS + NECK_LENGTH)
s3d.join(body, head)
s3d.hole(body, PCB_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0, angle=360))
s3d.chamfer(body, EDGE_CHAMFER, angle=20)