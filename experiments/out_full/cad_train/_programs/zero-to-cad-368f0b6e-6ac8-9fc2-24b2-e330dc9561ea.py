import sand3d as s3d

RIB_COUNT = 8
CIRCLE_RADIUS = 10
BASE_HEIGHT = 2
POLAR_RADIUS = 5
RIB_WIDTH = 1
RIB_DEPTH = 1
RIB_HEIGHT = 1

base = s3d.cylinder("ParametricSolid", CIRCLE_RADIUS * 2, BASE_HEIGHT)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
ribs = s3d.at(rib, z=BASE_HEIGHT, on=s3d.ring(RIB_COUNT, POLAR_RADIUS))
s3d.join(base, ribs)