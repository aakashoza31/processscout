import sand3d as s3d
import math

OUTER_DIAMETER = 40
INNER_DIAMETER = 30
HEIGHT = 30
INNER_FILLET = 1.5
OUTER_CHAMFER = 0.8
RIB_THICKNESS = 2
RIB_HEIGHT = 25
RIB_COUNT = 8

body = s3d.tube("XMountSocket", OUTER_DIAMETER, INNER_DIAMETER, HEIGHT)
s3d.soften(body, INNER_FILLET, angle=30)
rib = s3d.box("rib", RIB_THICKNESS, HEIGHT, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2), z=0)
s3d.join(body, ribs)
s3d.chamfer(body, OUTER_CHAMFER, edges="side", angle=30)