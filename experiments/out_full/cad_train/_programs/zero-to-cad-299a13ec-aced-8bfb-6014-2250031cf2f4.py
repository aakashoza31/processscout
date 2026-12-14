import sand3d as s3d

FLANGE_DIAMETER = 80
FLANGE_THICKNESS = 10
KNURL_OUTER_RADIUS = 30
KNURL_INNER_RADIUS = 20
KNURL_HEIGHT = 5

flange = s3d.extrude("Flange", s3d.polygon(6, FLANGE_DIAMETER), FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", KNURL_OUTER_RADIUS * 2, KNURL_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, boss)
s3d.hole(flange, KNURL_INNER_RADIUS * 2, depth=KNURL_HEIGHT, on=flange.face("top"))