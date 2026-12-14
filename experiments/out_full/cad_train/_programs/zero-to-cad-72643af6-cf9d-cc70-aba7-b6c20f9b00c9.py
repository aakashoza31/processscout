import sand3d as s3d

MAST_DIAMETER = 30.0
MAST_LENGTH = 80.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
CABLE_SLOT_WIDTH = 6.0
CABLE_SLOT_HEIGHT = 4.0
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 0.8

mast = s3d.cylinder("Mast", MAST_DIAMETER, MAST_LENGTH)
rib_tool = s3d.cylinder("rib", MAST_DIAMETER + 2 * RIB_HEIGHT, RIB_WIDTH)
ribs = s3d.at(rib_tool, on=[s3d.Frame((0, 0, z)) for z in (0, 10, 20, 30, 40, 50, 60, 70)])
s3d.join(mast, ribs)
s3d.fillet(mast, FILLET_RADIUS, edges="all")