import sand3d as s3d

INNER_RADIUS = 20
OUTER_RADIUS = 45
WHEEL_THICKNESS = 8
HUB_RADIUS = 12
SHAFT_BORE_DIAMETER = 6
RIB_COUNT = 8
RIB_WIDTH = 4
CHAMFER_DISTANCE = 1

wheel = s3d.revolve("wheel", [(0, 0), (INNER_RADIUS, 0), (OUTER_RADIUS, WHEEL_THICKNESS), (0, WHEEL_THICKNESS)])
rib_length = OUTER_RADIUS - HUB_RADIUS
rib_center = HUB_RADIUS + rib_length / 2
rib = s3d.box("rib", RIB_WIDTH, rib_length, WHEEL_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center))
s3d.join(wheel, ribs)
s3d.chamfer(wheel, CHAMFER_DISTANCE, edges="side")
s3d.hole(wheel, SHAFT_BORE_DIAMETER)