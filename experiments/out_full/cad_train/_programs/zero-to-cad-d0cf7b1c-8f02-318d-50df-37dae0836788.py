import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 15.0
WALL_THICKNESS = 5.0
CAVITY_RADIUS = 12.0
CAVITY_DEPTH = 8.0
CHAMFER_ANGLE = 30.0
MOUNT_HOLE_DIAMETER = 5.0

chamfer_length = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
base = s3d.extrude("XMountSocket", s3d.rect(WIDTH, DEPTH), HEIGHT)
base = s3d.chamfer(base, chamfer_length, edges="top")
s3d.pocket(base, s3d.circle(2 * CAVITY_RADIUS), depth=CAVITY_DEPTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, WIDTH - 2 * WALL_THICKNESS))