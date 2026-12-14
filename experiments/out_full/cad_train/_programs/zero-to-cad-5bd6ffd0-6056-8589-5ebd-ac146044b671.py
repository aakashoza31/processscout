import sand3d as s3d
import math

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_THICKNESS = 10
RIB_WIDTH = 20
RIB_THICKNESS = BLOCK_WIDTH
RIB_HEIGHT = 15
HOLE_DIAMETER = 8
HOLE_SPACING = 30
CSK_ANGLE = 82
CSK_DIAMETER = 12
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_THICKNESS)
rib_x = -BLOCK_LENGTH / 2 + RIB_WIDTH / 2
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, r=FILLET_RADIUS), RIB_HEIGHT), x=rib_x, z=BLOCK_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING), csk=(CSK_DIAMETER, CSK_ANGLE))
side_cut = s3d.at(s3d.box("side pocket tool", 10, 5, 30), y=BLOCK_WIDTH / 2 - 5 / 2, z=BLOCK_THICKNESS / 2)
s3d.cut(base, side_cut)