import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
FILLET_RADIUS_VERT = 5.0
FILLET_RADIUS_HORIZ = 2.0
OUTER_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 5.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 3.0

vertical = s3d.box("vertical plate", LEG_WIDTH, LEG_LENGTH, THICKNESS)
horizontal = s3d.box("horizontal plate", LEG_LENGTH, LEG_WIDTH, THICKNESS)
base = s3d.join(vertical, horizontal)
s3d.chamfer(base, OUTER_CHAMFER, angle=45)

rib_height = LEG_LENGTH - 2 * RIB_OFFSET
rib_vert = s3d.at(s3d.box("vertical rib", RIB_THICKNESS, RIB_WIDTH, rib_height), x=RIB_THICKNESS / 2, z=THICKNESS / 2 - rib_height / 2)
rib_horiz = s3d.at(s3d.box("horizontal rib", RIB_WIDTH, RIB_THICKNESS, rib_height), y=-RIB_THICKNESS / 2, z=THICKNESS / 2 - rib_height / 2)
s3d.join(base, rib_vert, rib_horiz)