import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
RIB_RADIUS = 5.0
RIB_HEIGHT = 2.0
RECT_RIB_WIDTH = 30.0
RECT_RIB_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_COUNT = 8
HOLE_RADIUS_FROM_CENTER = 25.0
CHAMFER_DISTANCE = 0.8

plate = s3d.cylinder("BasePlate", PLATE_DIAMETER, PLATE_THICKNESS)
central_rib = s3d.cylinder("CentralRib", 2 * RIB_RADIUS, RIB_HEIGHT)
s3d.join(plate, central_rib)
rect_rib = s3d.extrude("RectangularRib", s3d.rect(RECT_RIB_WIDTH, RECT_RIB_THICKNESS, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
rect_rib = s3d.at(rect_rib, z=PLATE_THICKNESS)
s3d.join(plate, rect_rib)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH - RIB_HEIGHT, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_FROM_CENTER).move(z=PLATE_THICKNESS))