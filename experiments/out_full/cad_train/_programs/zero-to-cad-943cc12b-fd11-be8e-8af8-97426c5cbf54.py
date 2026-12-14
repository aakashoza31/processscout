import sand3d as s3d

TOTAL_WIDTH = 70.0
TOTAL_DEPTH = 40.0
BASE_THICKNESS = 8.0
RIB_DIAMETER = 20.0
RIB_HEIGHT = 12.0
OUTER_FILLET = 3.0
RIB_CHAMFER = 1.0

base = s3d.box("base", TOTAL_WIDTH - 2 * OUTER_FILLET, TOTAL_DEPTH - 2 * OUTER_FILLET, BASE_THICKNESS)
band = s3d.box("perimeter band", TOTAL_WIDTH, TOTAL_DEPTH, OUTER_FILLET)
band = s3d.at(band, z=(BASE_THICKNESS - OUTER_FILLET) / 2)
s3d.join(base, band)
rib = s3d.cylinder("rib", RIB_DIAMETER, RIB_HEIGHT)
s3d.chamfer(rib, RIB_CHAMFER, edges="top")
rib = s3d.at(rib, z=BASE_THICKNESS)
s3d.join(base, rib)