import sand3d as s3d

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 10.0
CENTRAL_RADIUS = 20.0
FILLET_RADIUS = 2.0
KNURL_COUNT = 30
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 0.8
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
HOLE_RADIUS = FLANGE_OUTER_DIA / 2 - 8.0

flange = s3d.cylinder("flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
boss = s3d.cylinder("central boss", CENTRAL_RADIUS * 2, FLANGE_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(flange, boss)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
knurls = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_HEIGHT, KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, FLANGE_OUTER_DIA / 2 - KNURL_HEIGHT / 2))
knurls = s3d.at(knurls, z=FLANGE_THICKNESS)
s3d.join(flange, knurls)