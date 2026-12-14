import sand3d as s3d

FLANGE_OUTER_DIA = 80
FLANGE_THICKNESS = 10
CENTRAL_CUTOUT_DIA = 40
CUTOUT_DEPTH = 8
HOLE_DIA = 6
HOLE_SPACING = 30
FILLET_RADIUS = 1
CHAMFER_DIST = 1
TAB_LENGTH = 20
TAB_WIDTH = 10
RIB_THICKNESS = 2
RIB_HEIGHT = 5
RIB_SPACING = 15
RIB_COUNT = 3

flange = s3d.cylinder("flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, FLANGE_THICKNESS), x=FLANGE_OUTER_DIA / 2 - TAB_WIDTH / 2 + 1)
s3d.join(flange, tab, s3d.transform(s3d.copy(tab), mirror="x"))
s3d.hole(flange, CENTRAL_CUTOUT_DIA)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=FLANGE_OUTER_DIA / 2 - RIB_HEIGHT / 2))
s3d.join(flange, ribs)