import sand3d as s3d

GEAR_HEIGHT = 30
HUB_HEIGHT = 10
WORM_ROOT_DIAMETER = 12
TOOTH_HEIGHT = 3
HUB_DIAMETER = 30
HUB_CHAMFER = 2
HOLE_DIAMETER = 1
HOLE_COUNT = 12
HOLE_PATTERN_RADIUS = 10

hub = s3d.cylinder("Hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.chamfer(hub, HUB_CHAMFER, edges="top")
s3d.hole(hub, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
path = s3d.helix(WORM_ROOT_DIAMETER / 4, GEAR_HEIGHT * 0.92, GEAR_HEIGHT * 0.92)
worm = s3d.at(s3d.sweep("Worm", s3d.circle(WORM_ROOT_DIAMETER + TOOTH_HEIGHT), path), z=HUB_HEIGHT)
s3d.join(hub, worm)