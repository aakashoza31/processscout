import sand3d as s3d
BASE_HEIGHT = 12.0
COLLAR_HEIGHT = 8.0
BASE_RADIUS = 30.0
COLLAR_RADIUS = 45.0
WALL_THICKNESS = 4.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_RADIUS = COLLAR_RADIUS - WALL_THICKNESS / 2
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 40.0
CUTTER_EXTRA = 2.0
base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
collar = s3d.at(s3d.cylinder("collar", COLLAR_RADIUS * 2, COLLAR_HEIGHT - CHAMFER_DIST), z=BASE_HEIGHT)
s3d.join(base, collar)
bevel = s3d.at(s3d.extrude("collar top chamfer", s3d.circle(COLLAR_RADIUS * 2), CHAMFER_DIST, taper=45), z=BASE_HEIGHT + COLLAR_HEIGHT - CHAMFER_DIST)
s3d.join(base, bevel)
pocket = s3d.at(s3d.box("underside pocket cutter", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH + CUTTER_EXTRA), z=-CUTTER_EXTRA)
s3d.cut(base, pocket)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=RIB_LENGTH / 2, y=BASE_RADIUS, z=BASE_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_HEIGHT + COLLAR_HEIGHT + CUTTER_EXTRA, on=s3d.ring(4, HOLE_OFFSET_RADIUS).move(z=BASE_HEIGHT + COLLAR_HEIGHT))