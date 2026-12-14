import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
GUIDE_HEIGHT = 50.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0
TOP_FILLET_RADIUS = 3.0
BASE_CHAMFER_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.revolve("SpringGuide", [(0, 0), (outer_radius - BASE_CHAMFER_DEPTH, 0), (outer_radius, BASE_CHAMFER_DEPTH), (outer_radius, GUIDE_HEIGHT - TOP_FILLET_RADIUS), (outer_radius - TOP_FILLET_RADIUS + TOP_FILLET_RADIUS * 0.707, GUIDE_HEIGHT - TOP_FILLET_RADIUS + TOP_FILLET_RADIUS * 0.707), (outer_radius - TOP_FILLET_RADIUS, GUIDE_HEIGHT), (inner_radius, GUIDE_HEIGHT), (inner_radius, WALL_THICKNESS), (0, WALL_THICKNESS)])
rib = s3d.revolve("InnerRib", [(0, 0), (inner_radius, 0), (inner_radius, RIB_HEIGHT), (inner_radius - RIB_THICKNESS, RIB_HEIGHT), (inner_radius - RIB_THICKNESS, RIB_THICKNESS), (0, RIB_THICKNESS)])
s3d.join(body, rib)