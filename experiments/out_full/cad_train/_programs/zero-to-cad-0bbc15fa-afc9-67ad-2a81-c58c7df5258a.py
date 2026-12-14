import sand3d as s3d

RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
RIB_HEIGHT = 6.0
EDGE_FILLET = 1.0

rib = s3d.box("Rib", RIB_THICKNESS, RIB_SPACING, RIB_HEIGHT)
rib = s3d.at(rib, y=25.0)
rib = s3d.fillet(rib, EDGE_FILLET, edges="bottom")