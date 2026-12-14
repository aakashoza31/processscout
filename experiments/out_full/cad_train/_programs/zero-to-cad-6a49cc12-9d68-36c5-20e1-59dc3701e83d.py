import sand3d as s3d

DUCT_OUTER_RADIUS = 30.0
DUCT_INNER_RADIUS = 25.0
DUCT_LENGTH = 80.0
CHAMFER_DISTANCE = 2.0
VENT_HOLE_DIA = 5.0
EXTENSION_LENGTH = 15.0
EXTENSION_WIDTH = 20.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0

outer = s3d.cylinder("duct", 2 * DUCT_OUTER_RADIUS, DUCT_LENGTH)
extension = s3d.at(s3d.box("extension", EXTENSION_LENGTH, EXTENSION_WIDTH, DUCT_LENGTH), x=DUCT_OUTER_RADIUS)
s3d.join(outer, extension)
s3d.hole(outer, 2 * DUCT_INNER_RADIUS)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="top")
vent = s3d.at(s3d.cylinder("vent tool", VENT_HOLE_DIA, 2 * (DUCT_OUTER_RADIUS + EXTENSION_LENGTH)), x=-(DUCT_OUTER_RADIUS + EXTENSION_LENGTH), z=DUCT_LENGTH / 2, ry=90)
s3d.cut(outer, vent)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, DUCT_LENGTH), y=DUCT_OUTER_RADIUS - RIB_THICKNESS / 2)
s3d.join(outer, rib)