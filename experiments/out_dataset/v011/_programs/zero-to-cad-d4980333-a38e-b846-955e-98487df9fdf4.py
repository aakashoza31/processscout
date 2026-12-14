import sand3d as s3d

WIDTH = 60.0
DEPTH = 20.0
HEIGHT = 8.0
FILLET_RADIUS = 1.0
SPLIT_GAP = 2.0
SPLIT_DEPTH = 4.0
PIN_HOLE_DIAMETER = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.3

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)
s3d.hole(base, PIN_HOLE_DIAMETER)
s3d.pocket(base, s3d.rect(SPLIT_GAP, DEPTH), depth=HEIGHT, on=base.face("top"))
rib = s3d.at(s3d.box("Reinforcement rib", RIB_WIDTH, DEPTH, RIB_HEIGHT), z=HEIGHT - RIB_HEIGHT / 2)
s3d.join(base, rib)
