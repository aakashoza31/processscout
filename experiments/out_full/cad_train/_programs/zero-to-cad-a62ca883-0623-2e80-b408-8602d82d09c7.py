import sand3d as s3d

HUB_DIAMETER = 40.0
HUB_HEIGHT = 15.0
SIDE_COLLAR_THICKNESS = 10.0
SIDE_COLLAR_WIDTH = 8.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
SENSOR_HOLE_DIAMETER = 5.0
SENSOR_HOLE_DEPTH = 8.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DEPTH = 20.0

hub_radius = HUB_DIAMETER / 2
outer_radius = hub_radius + SIDE_COLLAR_THICKNESS
total_height = SIDE_COLLAR_WIDTH + HUB_HEIGHT

result = s3d.revolve("result", [(0, 0), (outer_radius, 0), (outer_radius, total_height - CHAMFER_DISTANCE), (hub_radius + CHAMFER_DISTANCE, total_height), (0, total_height)])
cavity = s3d.at(s3d.cylinder("central cavity", HUB_DIAMETER, HUB_HEIGHT + CHAMFER_DISTANCE), z=SIDE_COLLAR_WIDTH)
s3d.cut(result, cavity)
s3d.hole(result, SENSOR_HOLE_DIAMETER, depth=SENSOR_HOLE_DEPTH)
groove = s3d.at(s3d.box("groove cutter", GROOVE_DEPTH, 2 * outer_radius, GROOVE_WIDTH), x=outer_radius - GROOVE_DEPTH / 2, z=SIDE_COLLAR_WIDTH + HUB_HEIGHT / 2)
s3d.cut(result, groove)
s3d.hole(result, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((outer_radius, 0, 0)), s3d.Frame((-outer_radius, 0, 0))], depth=MOUNT_HOLE_DEPTH)