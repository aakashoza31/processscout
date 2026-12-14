import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 80
PLATE_THICKNESS = 8
RIB_WIDTH = 10
RIB_THICKNESS = 6
HOLE_DIAMETER = 5
COUNTERSINK_ANGLE = 90
RELIEF_RADIUS = 0.5
CHAMFER_EDGE = 1
HOLE_OFFSET = 20

plate = s3d.extrude("plate with ribs", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
rib_z = PLATE_THICKNESS
horizontal_rib = s3d.at(s3d.extrude("horizontal rib", s3d.rect(PLATE_LENGTH - 2 * RIB_WIDTH, RIB_WIDTH), RIB_THICKNESS), z=rib_z)
vertical_rib = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH), RIB_THICKNESS), z=rib_z)
cross_rib = s3d.at(s3d.extrude("cross rib", s3d.rect(RIB_WIDTH, PLATE_LENGTH - 2 * RIB_WIDTH), RIB_THICKNESS), z=rib_z)
s3d.join(plate, horizontal_rib, vertical_rib, cross_rib)
s3d.chamfer(plate, CHAMFER_EDGE, edges="side", angle=45)