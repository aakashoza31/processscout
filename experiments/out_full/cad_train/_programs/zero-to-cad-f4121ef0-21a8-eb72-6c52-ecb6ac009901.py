import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
LENGTH = 80.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
RIB_COUNT = 6
RIB_RADIUS = 3.0
RIB_HEIGHT = 5.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
MIDPLANE_Z = LENGTH / 2

# Revolve uses (radius, height), so the quarter-round transitions form the foot.
tube = s3d.revolve("Tube", [
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    (OUTER_RADIUS, FILLET_RADIUS),
    (OUTER_RADIUS, LENGTH),
    (INNER_RADIUS, LENGTH),
    (INNER_RADIUS, FILLET_RADIUS),
    (INNER_RADIUS + FILLET_RADIUS, 0),
])
ribs = s3d.at(s3d.cylinder("Rib", 2 * RIB_RADIUS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS + RIB_HEIGHT / 2))
ribs = s3d.at(ribs, z=MIDPLANE_Z)
s3d.join(tube, ribs)