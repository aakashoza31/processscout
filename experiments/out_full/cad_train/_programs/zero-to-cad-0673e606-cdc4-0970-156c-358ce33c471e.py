import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60
BLOCK_HEIGHT = 30
CENTRAL_BORE_DIA = 20
CORNER_FILLET_RADIUS = 2
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_OFFSET = 15
RIB_WIDTH = 8
RIB_HEIGHT = 12
RIB_DEPTH = 4
RIB_PITCH = 20

body = s3d.extrude("HexBlock", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.sqrt(3)), BLOCK_HEIGHT)
s3d.chamfer(body, CORNER_FILLET_RADIUS / 2, edges="side")
s3d.fillet(body, CORNER_FILLET_RADIUS, edges="top")
s3d.hole(body, CENTRAL_BORE_DIA)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(6, MOUNT_HOLE_OFFSET))
s3d.pocket(body, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=s3d.grid(2, 1, RIB_PITCH).move(y=0).offset(BLOCK_HEIGHT))