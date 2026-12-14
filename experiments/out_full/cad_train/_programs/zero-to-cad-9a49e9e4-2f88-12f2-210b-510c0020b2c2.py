import sand3d as s3d
import math

OUTER_DIA = 80.0
INNER_DIA = 30.0
GROOVE_DIA = 45.0
GROOVE_DEPTH = 5.0
THICKNESS = 10.0
CHAMFER = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 30.0
NUM_HOLES = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 20.0
RIB_GAP = 0.5

body = s3d.extrude("upper annulus", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(body, GROOVE_DIA, depth=THICKNESS)

lower = s3d.extrude("lower annulus", s3d.circle(GROOVE_DIA), GROOVE_DEPTH)
s3d.hole(lower, INNER_DIA, depth=GROOVE_DEPTH)
s3d.join(body, lower)

s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(NUM_HOLES, MOUNT_HOLE_RADIUS))
rib_offset = INNER_DIA / 2 + RIB_WIDTH / 2 + RIB_GAP
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS), x=rib_offset)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER, angle=1.0)