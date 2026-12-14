import sand3d as s3d

PORT_RADIUS = 20.0
SOCKET_RADIUS = 30.0
WALL_THICKNESS = 5.0
HEIGHT = 60.0
THROUGH_HOLE_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
VENT_COUNT = 8
VENT_RADIUS = 1.0
VENT_OFFSET = 2.0
OUTER_TOP_DIAMETER = SOCKET_RADIUS + WALL_THICKNESS
INNER_TOP_DIAMETER = SOCKET_RADIUS

outer = s3d.loft("outer", s3d.at(s3d.circle(2 * (PORT_RADIUS + WALL_THICKNESS)), z=0), s3d.at(s3d.polygon(8, OUTER_TOP_DIAMETER), z=HEIGHT))
inner = s3d.loft("inner", s3d.at(s3d.circle(2 * PORT_RADIUS), z=0), s3d.at(s3d.polygon(8, INNER_TOP_DIAMETER), z=HEIGHT))
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="end", angle=30)