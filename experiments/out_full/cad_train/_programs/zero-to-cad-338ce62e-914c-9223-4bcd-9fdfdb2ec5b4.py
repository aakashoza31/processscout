import sand3d as s3d

OUTER_DIA = 80.0
PLATE_THK = 5.0
CLEARANCE_HOLE_DIA = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0

plate = s3d.extrude("plate", s3d.circle(OUTER_DIA), PLATE_THK)
s3d.hole(plate, CLEARANCE_HOLE_DIA)
rib = s3d.at(s3d.extrude("rib", s3d.circle(CLEARANCE_HOLE_DIA + 2 * RIB_WIDTH), RIB_HEIGHT), z=PLATE_THK)
s3d.hole(rib, CLEARANCE_HOLE_DIA)
s3d.join(plate, rib)