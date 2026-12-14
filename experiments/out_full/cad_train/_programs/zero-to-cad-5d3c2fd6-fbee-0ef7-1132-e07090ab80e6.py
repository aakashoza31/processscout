import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 3.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
rib = s3d.at(s3d.extrude("rib", s3d.circle(OUTER_DIAMETER), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.hole(rib, INNER_DIAMETER + 2 * RIB_WIDTH)
s3d.join(plate, rib)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.ring(8, (INNER_DIAMETER + OUTER_DIAMETER) / 4).offset(0))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")