import sand3d as s3d
import math

OUTER_RADIUS = 40
INNER_RADIUS = 20
RECESS_WIDTH = 5
FLANGE_THICKNESS = 5
GUIDE_HEIGHT = 60
RECESS_DEPTH = 2
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 30
FILLET_RADIUS = 1

flange = s3d.extrude("flange", s3d.circle(OUTER_RADIUS * 2), FLANGE_THICKNESS)
guide = s3d.at(s3d.extrude("guide", s3d.circle((INNER_RADIUS + RECESS_WIDTH) * 2), GUIDE_HEIGHT - FLANGE_THICKNESS), z=FLANGE_THICKNESS)
s3d.join(flange, guide)
s3d.hole(flange, INNER_RADIUS * 2)
s3d.hole(flange, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.soften(flange, FILLET_RADIUS, angle=20)