import sand3d as s3d
import math

PIPE_OUTER_RADIUS = 10
PIPE_WALL_THICKNESS = 3
PIPE_INNER_RADIUS = PIPE_OUTER_RADIUS - PIPE_WALL_THICKNESS
BEND_CENTER_RADIUS = 30
INLET_FILLET_RADIUS = 2
FLANGE_THICKNESS = 5
FLANGE_EXTRA = 5
FLANGE_RADIUS = BEND_CENTER_RADIUS + PIPE_OUTER_RADIUS + FLANGE_EXTRA
HOLE_DIAMETER = 5
HOLE_COUNT = 4
HOLE_CIRCLE_RADIUS = FLANGE_RADIUS - 10
KNURL_PITCH = 3
KNURL_WIDTH = 1
KNURL_DEPTH = 0.5
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = 4
SLOT_WIDTH = 4
SLOT_LENGTH = 20

path = s3d.arc(center=(0, 0), r=BEND_CENTER_RADIUS, start=0, end=90)
elbow = s3d.transform(s3d.sweep("elbow", s3d.circle(2 * PIPE_OUTER_RADIUS), path), rx=90)
bore = s3d.transform(s3d.sweep("bore", s3d.circle(2 * PIPE_INNER_RADIUS), path), rx=90)
s3d.cut(elbow, bore)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), x=-FLANGE_THICKNESS/2, y=0, z=BEND_CENTER_RADIUS, ry=90)
s3d.join(elbow, flange)
cb = s3d.at(s3d.cylinder("counterbore", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH+PIPE_OUTER_RADIUS), x=-(COUNTERBORE_DEPTH+PIPE_OUTER_RADIUS)/2, y=0, z=BEND_CENTER_RADIUS, ry=90)
s3d.cut(elbow, cb)
slot_depth = FLANGE_THICKNESS/2 + PIPE_OUTER_RADIUS
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, slot_depth), x=-slot_depth/2, y=0, z=BEND_CENTER_RADIUS, ry=90)
s3d.cut(elbow, slot)