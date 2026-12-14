import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 30.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0

base = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(base, INNER_DIAMETER)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT), z=THICKNESS, on=s3d.ring(4, OUTER_DIAMETER / 2 - RIB_LENGTH / 2))
s3d.join(base, ribs)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.hole(base, INNER_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))