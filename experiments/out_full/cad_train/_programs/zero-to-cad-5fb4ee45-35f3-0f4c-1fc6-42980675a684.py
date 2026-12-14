import sand3d as s3d

BASE_DIAMETER = 40.0
SPACER_HEIGHT = 20.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 10.0
BOTTOM_FILLET = 2.0
TOP_CHAMFER = 1.0

spacer = s3d.cylinder("Spacer", BASE_DIAMETER, SPACER_HEIGHT)
s3d.hole(spacer, HOLE_DIAMETER)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=BASE_DIAMETER / 2 - RIB_THICKNESS / 2, z=(SPACER_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(spacer, rib)
s3d.fillet(spacer, BOTTOM_FILLET, edges="bottom")
s3d.chamfer(spacer, TOP_CHAMFER, edges="top")