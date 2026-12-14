import sand3d as s3d

HUB_OUTER_RADIUS = 40
HUB_HEIGHT = 20
BORE_DIAMETER = 20
GROOVE_WIDTH = 10
GROOVE_DEPTH = 5
CHAMFER_DISTANCE = 1

hub = s3d.cylinder("Hub", 2 * HUB_OUTER_RADIUS, HUB_HEIGHT)
s3d.hole(hub, BORE_DIAMETER)
s3d.chamfer(hub, CHAMFER_DISTANCE, angle=30)
grooves = s3d.box("Split groove", GROOVE_WIDTH, HUB_HEIGHT - 2 * CHAMFER_DISTANCE, GROOVE_DEPTH)
groove_x = HUB_OUTER_RADIUS - GROOVE_DEPTH / 2
groove_z = HUB_HEIGHT / 2 - GROOVE_DEPTH / 2
grooves = s3d.at(grooves, x=groove_x, z=groove_z)
other_groove = s3d.transform(s3d.copy(grooves), mirror="x")
s3d.cut(hub, grooves, other_groove)