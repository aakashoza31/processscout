import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 50.0
FLANGE_THICKNESS = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 6.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING_X = 12.0
RIB_SPACING_Y = 12.0
FILLET_RADIUS = 2.0

flange = s3d.at(s3d.box("result", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), z=RIB_THICKNESS)
s3d.pocket(flange, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=flange.face("top"))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(7, 4, RIB_SPACING_X, RIB_SPACING_Y).move(x=-2.5, y=-3), z=0)
s3d.join(flange, ribs)
s3d.fillet(flange, FILLET_RADIUS, edges="top")