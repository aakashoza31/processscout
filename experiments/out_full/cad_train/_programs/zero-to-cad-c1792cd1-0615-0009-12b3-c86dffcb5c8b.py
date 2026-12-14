import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 12.0
LENGTH = 50.0
FLANGE_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 4.0
OUTER_FILLET = 2.0
BORE_DIAMETER = INNER_RADIUS * 2
SPLIT_GAP = 2.0
CHAMFER_DIST = 0.8

body = s3d.cylinder("body", OUTER_RADIUS * 2, LENGTH)
flange = s3d.at(s3d.box("flange", OUTER_RADIUS * 2, OUTER_RADIUS * 2, FLANGE_HEIGHT), z=LENGTH)
s3d.fillet(flange, OUTER_FILLET, edges="all")
s3d.join(body, flange)
s3d.hole(body, BORE_DIAMETER)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), y=OUTER_RADIUS + RIB_DEPTH / 2, z=(LENGTH - RIB_HEIGHT) / 2)
