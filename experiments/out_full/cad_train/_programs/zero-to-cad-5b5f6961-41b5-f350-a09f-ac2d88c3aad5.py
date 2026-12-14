import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
HEIGHT = 80.0
BASE_THICKNESS = 10.0
CENTRAL_BORE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 5.0
EDGE_CHAMFER = 0.8

holder = s3d.revolve("DigitalDisplayHolder", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, BASE_THICKNESS), (INNER_RADIUS, HEIGHT - BASE_THICKNESS), (INNER_RADIUS, HEIGHT), (0, HEIGHT)])
s3d.hole(holder, CENTRAL_BORE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
s3d.hole(holder, MOUNT_HOLE_DIAMETER, on=s3d.ring(3, (INNER_RADIUS + OUTER_RADIUS) / 2, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0))))
s3d.chamfer(holder, EDGE_CHAMFER, angle=4.58)