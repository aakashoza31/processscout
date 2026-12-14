import sand3d as s3d

LEG_LENGTH = 40.0
THICKNESS = 6.0
CORNER_RADIUS = 2.0
VENT_SLIT_WIDTH = 3.0
VENT_SLIT_LENGTH = LEG_LENGTH - 10.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = THICKNESS - 2.0
GUSSET_WIDTH = 8.0
GUSSET_HEIGHT = 8.0
CHAMFER_SIZE = 0.8

horizontal = s3d.at(s3d.box("horizontal leg", LEG_LENGTH, THICKNESS, THICKNESS), z=0)
vertical = s3d.box("vertical leg", THICKNESS, LEG_LENGTH, THICKNESS)
gusset = s3d.at(s3d.box("gusset", GUSSET_WIDTH, GUSSET_HEIGHT, THICKNESS), x=THICKNESS / 2, y=THICKNESS / 2)
s3d.join(horizontal, vertical, gusset)
s3d.cut(horizontal, s3d.at(s3d.box("vent slit", VENT_SLIT_LENGTH, VENT_SLIT_WIDTH, THICKNESS * 3), x=LEG_LENGTH / 2, z=-THICKNESS))
s3d.hole(horizontal, BLIND_HOLE_DIAMETER, on=(THICKNESS / 2, LEG_LENGTH / 2), depth=BLIND_HOLE_DEPTH)
s3d.chamfer(horizontal, CHAMFER_SIZE, edges="top bottom")