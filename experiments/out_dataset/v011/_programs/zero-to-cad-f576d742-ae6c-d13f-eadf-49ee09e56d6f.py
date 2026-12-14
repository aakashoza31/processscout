import sand3d as s3d

BASE_RADIUS = 20.0
BASE_THICKNESS = 5.0
FILLET_RADIUS = 1.0
CONE_HEIGHT = 15.0
CONE_TOP_RADIUS = 5.0
CENTRAL_HOLE_DIAMETER = 4.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6

body = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_THICKNESS)
cone = s3d.at(s3d.cone("cone", 2 * BASE_RADIUS, CONE_HEIGHT, d2=2 * CONE_TOP_RADIUS), z=BASE_THICKNESS)
s3d.join(body, cone)
s3d.soften(body, FILLET_RADIUS, angle=12)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, CONE_HEIGHT), z=BASE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, BASE_RADIUS - RIB_THICKNESS / 2))
s3d.join(body, ribs)