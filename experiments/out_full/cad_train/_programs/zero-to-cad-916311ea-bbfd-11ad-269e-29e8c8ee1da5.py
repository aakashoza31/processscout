import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 12.0
HOLE_SPACING = 40.0
CONNECTOR_RIB_HEIGHT = 3.0
TRI_RADIUS = HOLE_SPACING / (3**0.5)

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(3, TRI_RADIUS))
web = s3d.at(s3d.extrude("Connector web", s3d.polygon(3, 2 * TRI_RADIUS), CONNECTOR_RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, web)