import sand3d as s3d

SHORT_ARM_WIDTH = 20.0
SHORT_ARM_LENGTH = 50.0
LONG_ARM_LENGTH = 80.0
THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
EDGE_CLEARANCE = 4.0
CHAMFER_SIZE = 0.2

vertical = s3d.at(s3d.box("Vertical leg", SHORT_ARM_WIDTH, SHORT_ARM_LENGTH, THICKNESS), x=-38.5, y=0, z=22.5)
horizontal = s3d.at(s3d.box("Horizontal leg", LONG_ARM_LENGTH, SHORT_ARM_WIDTH, THICKNESS), x=11.5, y=-15, z=22.5)
base = s3d.join(vertical, horizontal)
s3d.hole(base, HOLE_DIAMETER, on=[(-41.5, 0), (-21.5, -15)])
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, SHORT_ARM_LENGTH), x=-50, y=0)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")