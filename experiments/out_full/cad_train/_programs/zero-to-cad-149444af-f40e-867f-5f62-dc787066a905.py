import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 15.0
RIB_COUNT = 8
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
CLEARANCE_HOLE_DIAMETER = 3.0
CLEARANCE_HOLE_COUNT = 12
CLEARANCE_HOLE_RADIUS = 20.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ring = s3d.revolve("Ring", [(inner_radius, 0), (outer_radius, 0), (outer_radius, HEIGHT - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, HEIGHT), (inner_radius + CHAMFER_DISTANCE, HEIGHT), (inner_radius, HEIGHT - CHAMFER_DISTANCE)])
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, outer_radius - WALL_THICKNESS / 2), z=-RIB_HEIGHT)
s3d.join(ring, ribs)