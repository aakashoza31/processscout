import sand3d as s3d

FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 8.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 20.0
CENTRAL_POLYGON_SIDES = 12
DODECAGON_RADIUS = 18.0
STAR_POINT_COUNT = 5
STAR_OUTER_RADIUS = 6.0
STAR_INNER_RADIUS = 3.0
STAR_COUNT = 12
STAR_MARGIN = 5.0
RIB_WIDTH = 20.0
RIB_LENGTH = 5.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIA = 5.0
CUTTER_EXTRA_DEPTH = 2.0

flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
tab_x = FLANGE_RADIUS - TAB_WIDTH / 2 - 2.0
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, FLANGE_THICKNESS), x=tab_x)
s3d.join(flange, tab)
central = s3d.at(s3d.extrude("central cutter", s3d.polygon(CENTRAL_POLYGON_SIDES, DODECAGON_RADIUS * 2), FLANGE_THICKNESS + 2 * CUTTER_EXTRA_DEPTH), z=-CUTTER_EXTRA_DEPTH, rz=15)
s3d.cut(flange, central)
# Star outline: five alternating outer/inner vertices at 36-degree intervals, rounded to 0.01 mm.
STAR_OUTLINE = [(6,0),(2.43,1.76),(1.85,5.71),(-0.93,2.85),(-4.85,3.53),(-3,0),(-4.85,-3.53),(-0.93,-2.85),(1.85,-5.71),(2.43,-1.76)]
star = s3d.extrude("star cutter", s3d.poly(STAR_OUTLINE), FLANGE_THICKNESS + 2 * CUTTER_EXTRA_DEPTH)
star = s3d.at(star, z=-CUTTER_EXTRA_DEPTH)
stars = s3d.at(star, on=s3d.ring(STAR_COUNT, FLANGE_RADIUS - STAR_OUTER_RADIUS - STAR_MARGIN))
s3d.cut(flange, stars)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, rib)