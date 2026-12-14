import sand3d as s3d
import math

WIDTH = 50.0
DEPTH = 30.0
HEIGHT = 15.0
TOP_RADIUS = 5.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_OFFSET_X = 15.0
MOUNT_HOLE_X = 38.0
MOUNT_HOLE_Y = 7.5
MOUNT_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 4.0
CHAMFER = 0.5

ARC_CENTER_Y = HEIGHT - TOP_RADIUS - (WIDTH / 2) ** 2 / (2 * TOP_RADIUS)
ARC_RADIUS = HEIGHT - ARC_CENTER_Y
ARC_START = math.degrees(math.atan2(HEIGHT - TOP_RADIUS - ARC_CENTER_Y, WIDTH / 2))
ARC_END = 180 - ARC_START
profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT - TOP_RADIUS - HEIGHT / 2), s3d.arc(center=(0, ARC_CENTER_Y - HEIGHT / 2), r=ARC_RADIUS, start=ARC_START, end=ARC_END)])
body = s3d.extrude("ButtonBody", profile, DEPTH)
s3d.chamfer(body, CHAMFER, edges="side")
slot = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), DEPTH + 2 * CHAMFER)
s3d.at(slot, x=SLOT_OFFSET_X + SLOT_LENGTH / 2 - WIDTH / 2, y=0, z=-CHAMFER)
s3d.cut(body, slot)
s3d.hole(body, MOUNT_DIAMETER, on=(MOUNT_HOLE_X - WIDTH / 2, 0), cbore=(CBORE_DIAMETER, CBORE_DEPTH))