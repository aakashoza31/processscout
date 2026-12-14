import sand3d as s3d

PLATE_WIDTH = 7.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 2.0
ROD_RADIUS = 1.5
ROD_LENGTH = 40.0
END_FILLET_RADIUS = 1.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rod_outline = s3d.poly([(0, 0), (ROD_RADIUS, 0), (ROD_RADIUS, ROD_LENGTH - END_FILLET_RADIUS), s3d.tangent_arc(to=(ROD_RADIUS - END_FILLET_RADIUS, ROD_LENGTH)), (0, ROD_LENGTH)])
rod = s3d.revolve("Rod", rod_outline)
rod = s3d.at(rod, z=PLATE_THICKNESS)
s3d.join(plate, rod)