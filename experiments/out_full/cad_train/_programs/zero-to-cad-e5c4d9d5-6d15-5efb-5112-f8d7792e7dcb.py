import sand3d as s3d
import math

BEND_RADIUS = 30.0
PIPE_OD = 15.0
PIPE_WALL = 2.0
FILLET_RADIUS = 2.0
FLANGE_THICKNESS = 5.0
FLANGE_EXTRA = 10.0
BOLT_DIA = 4.0
BOLT_PATTERN_RADIUS = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 6.0
RIB_THICK = 3.0

FLANGE_RADIUS = BEND_RADIUS + PIPE_OD / 2 + FLANGE_EXTRA
PIPE_ID = PIPE_OD - 2 * PIPE_WALL
TUBE_RADIUS = PIPE_OD / 2
TUBE_INNER_RADIUS = PIPE_ID / 2

flange = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
s3d.hole(flange, BOLT_DIA, on=s3d.ring(4, BOLT_PATTERN_RADIUS))
bend_path = s3d.arc(center=(0, 0), r=BEND_RADIUS, start=0, end=90)
elbow = s3d.sweep("elbow", s3d.circle(PIPE_OD), bend_path)
s3d.transform(elbow, x=-BEND_RADIUS, z=FLANGE_THICKNESS, rx=90)
s3d.join(flange, elbow)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICK)
s3d.at(rib, x=-BEND_RADIUS / 2, z=FLANGE_THICKNESS - RIB_THICK)
s3d.join(flange, rib)