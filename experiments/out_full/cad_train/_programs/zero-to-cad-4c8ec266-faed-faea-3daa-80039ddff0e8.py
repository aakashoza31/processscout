import sand3d as s3d

LEG_LENGTH = 80.0
LEG_THICKNESS = 8.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.4
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
HOLE_OFFSET = 12.0
HOLE_SPACING = 40.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_OFFSET_ALONG_LEG = 20.0

vertical = s3d.at(s3d.box("Vertical leg", LEG_THICKNESS, LEG_LENGTH, LEG_THICKNESS), x=LEG_THICKNESS / 2)
horizontal = s3d.at(s3d.box("Horizontal leg", LEG_LENGTH, LEG_THICKNESS, LEG_THICKNESS), y=LEG_THICKNESS / 2)
footprint = s3d.join(vertical, horizontal)
s3d.fillet(footprint, FILLET_RADIUS, edges="side")
rib_center_x = LEG_THICKNESS - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, LEG_THICKNESS), x=rib_center_x, y=RIB_OFFSET_ALONG_LEG, z=LEG_THICKNESS / 2)
s3d.join(footprint, rib)
s3d.chamfer(footprint, CHAMFER_SIZE, angle=30)