import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0
FILLET_RADIUS = 2.0
DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 2.5

plate = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((BASE_RADIUS - RIB_WIDTH / 2, 0, BASE_HEIGHT)), s3d.Frame((0, BASE_RADIUS - RIB_WIDTH / 2, BASE_HEIGHT)), s3d.Frame((-(BASE_RADIUS - RIB_WIDTH / 2), 0, BASE_HEIGHT)), s3d.Frame((0, -(BASE_RADIUS - RIB_WIDTH / 2), BASE_HEIGHT))])
s3d.join(plate, ribs)
s3d.hole(plate, DIAMETER, on=s3d.ring(4, BASE_RADIUS / 2))