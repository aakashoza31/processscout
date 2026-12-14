import sand3d as s3d

BASE_SQUARE_SIZE = 40.0
TOP_RADIUS = 20.0
HEIGHT_TOP = 60.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 20.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 5.0
RIB_SPACING = 15.0
RIB_OVERLAP = 0.5

part = s3d.loft("LoftedRecessPart", s3d.rect(BASE_SQUARE_SIZE, BASE_SQUARE_SIZE), s3d.at(s3d.circle(2 * TOP_RADIUS), z=HEIGHT_TOP))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("end"))
num_ribs = int((2 * TOP_RADIUS) // RIB_SPACING)
rib_center_radius = TOP_RADIUS - RIB_THICKNESS / 2 - RIB_OVERLAP
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, HEIGHT_TOP)
ribs = s3d.at(rib, on=s3d.ring(num_ribs, rib_center_radius))
s3d.join(part, ribs)