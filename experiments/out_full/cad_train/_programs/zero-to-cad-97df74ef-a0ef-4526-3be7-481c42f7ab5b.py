import sand3d as s3d

OUTER_RADIUS = 45.0
THICKNESS = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
COVER_HEIGHT = 8.0
CHAMFER = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_RADIAL_OFFSET = 30.0
HOLE_COUNT = 3

INNER_RADIUS = OUTER_RADIUS - THICKNESS
cover = s3d.cylinder("cover", OUTER_RADIUS * 2, COVER_HEIGHT)
s3d.chamfer(cover, CHAMFER, angle=30.0)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, COVER_HEIGHT), x=OUTER_RADIUS - RIB_WIDTH / 2, y=COVER_HEIGHT / 2)
s3d.join(cover, rib)
cavity = s3d.at(s3d.cylinder("cavity", INNER_RADIUS * 2, COVER_HEIGHT + 2.0), z=-1.0)
s3d.cut(cover, cavity)