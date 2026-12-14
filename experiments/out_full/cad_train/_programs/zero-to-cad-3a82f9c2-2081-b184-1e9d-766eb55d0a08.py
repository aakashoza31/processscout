import sand3d as s3d
import math

PULLEY_OUTER_RADIUS = 40.0
PULLEY_THICKNESS = 10.0
HUB_RADIUS = 15.0
HUB_HEIGHT = 6.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 3.0
RIB_COUNT = 8
BLIND_HOLE_DIA = 4.0
BLIND_HOLE_DEPTH = 3.0
GROOVE_RADIUS = PULLEY_OUTER_RADIUS - 1.5
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
CHAMFER_SIZE = 0.5
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 2.0

body = s3d.loft("Pulley", s3d.at(s3d.circle(HUB_RADIUS * 2), z=0), s3d.at(s3d.circle(HUB_RADIUS * 2), z=HUB_HEIGHT), s3d.at(s3d.circle(PULLEY_OUTER_RADIUS * 2), z=PULLEY_THICKNESS))
slots = s3d.at(s3d.box("RibSlot", RIB_HEIGHT, RIB_WIDTH, HUB_HEIGHT), x=HUB_RADIUS - RIB_HEIGHT / 2, z=-HUB_HEIGHT / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.cut(body, slots)
s3d.hole(body, GROOVE_WIDTH, on=(GROOVE_RADIUS, 0), depth=GROOVE_DEPTH)
s3d.hole(body, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="end")
s3d.chamfer(body, CHAMFER_SIZE, edges="hole.rim")