import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
THICKNESS = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_COUNT = 16
HOLE_DIAMETER = 4.0
HOLE_COUNT = 8
HOLE_OFFSET = 5.0
CHAMFER = 0.5

ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), z=THICKNESS, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2))
s3d.join(ring, ribs)
s3d.hole(ring, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, INNER_DIAMETER / 2 + HOLE_OFFSET))
s3d.chamfer(ring, CHAMFER, edges="top")