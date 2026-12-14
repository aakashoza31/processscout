import sand3d as s3d

GEAR_THICKNESS = 8
HUB_RADIUS = 20
CENTRAL_HOLE_DIAMETER = 4
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 3
RIB_HEIGHT = 2
RIB_COUNT = 8

gear = s3d.cylinder("Gear", 2 * HUB_RADIUS, GEAR_THICKNESS)
s3d.hole(gear, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(gear, CHAMFER_DISTANCE, angle=30)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, GEAR_THICKNESS), on=s3d.ring(RIB_COUNT, HUB_RADIUS))
s3d.join(gear, ribs)