import sand3d as s3d

PLATE_WIDTH = 6.0
PLATE_LENGTH = 17.5 * 2
PLATE_THICKNESS = 1.0
WEB_WIDTH = 0.75 * 2
WEB_HEIGHT = 28.0
WEB_EDGE_RADIUS = 0.5
PLATE_END_RADIUS = 0.75

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
web = s3d.at(s3d.extrude("Web", s3d.rect(WEB_WIDTH, PLATE_LENGTH), WEB_HEIGHT), z=PLATE_THICKNESS)
part = s3d.join(plate, web)
s3d.soften(part, WEB_EDGE_RADIUS, angle=0.01)
s3d.at(part, z=0)