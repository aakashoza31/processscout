import sand3d as s3d

LEG_WIDTH = 20.0
VERTICAL_LEG_LENGTH = 60.0
HORIZONTAL_LEG_LENGTH = 80.0
THICKNESS = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 10.0
INNER_FILLET_RADIUS = 3.0
GUSSET_SIZE = 20.0

vertical = s3d.at(s3d.box("vertical leg", LEG_WIDTH, VERTICAL_LEG_LENGTH, THICKNESS), x=-20, z=4)
horizontal = s3d.at(s3d.box("horizontal leg", HORIZONTAL_LEG_LENGTH, LEG_WIDTH, THICKNESS), z=4)
plate = s3d.join(vertical, horizontal)
s3d.fillet(plate, INNER_FILLET_RADIUS, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=[(-10, 10), (-10, 40), (10, 10), (40, 10)])
gusset = s3d.at(s3d.box("gusset", GUSSET_SIZE, GUSSET_SIZE, THICKNESS), x=-10, y=10, z=0, rz=45)
s3d.join(plate, gusset)