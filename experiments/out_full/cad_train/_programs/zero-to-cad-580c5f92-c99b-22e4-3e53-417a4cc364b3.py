import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 6.0
RIB_LENGTH = 12.0
HOLE_DIAMETER = 4.0
HOLE_MARGIN = 5.0
HOLE_DEPTH = THICKNESS - 0.5
CHAMFER_SIZE = 0.8

horizontal = s3d.box("Horizontal leg", LEG_LENGTH, THICKNESS, THICKNESS)
vertical = s3d.box("Vertical leg", THICKNESS, LEG_LENGTH, THICKNESS)
rib = s3d.at(s3d.box("Corner rib", RIB_LENGTH, RIB_LENGTH, THICKNESS), x=THICKNESS, y=THICKNESS)
s3d.join(horizontal, vertical, rib)
s3d.chamfer(horizontal, CHAMFER_SIZE)