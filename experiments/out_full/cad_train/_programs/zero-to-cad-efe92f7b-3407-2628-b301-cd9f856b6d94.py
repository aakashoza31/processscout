import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_HEIGHT = 8.0
PLATFORM_RADIUS = 25.0
PLATFORM_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_OFFSET = 12.0
CHAMFER_SIZE = 0.5

base = s3d.cylinder("base", BASE_DIAMETER, BASE_HEIGHT)
platform = s3d.extrude("platform", s3d.polygon(8, PLATFORM_RADIUS), PLATFORM_HEIGHT)
platform = s3d.chamfer(platform, CHAMFER_SIZE, edges="top")
platform = s3d.at(platform, z=BASE_HEIGHT)
s3d.join(base, platform)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(HOLE_OFFSET, 0))