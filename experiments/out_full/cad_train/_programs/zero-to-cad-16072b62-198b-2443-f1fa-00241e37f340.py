import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
CAP_HEIGHT = 30.0
DRAFT_ANGLE_DEG = 30.0
CENTRAL_HOLE_DIAMETER = 10.0
VENT_WIDTH = 4.0
VENT_HEIGHT = 10.0
VENT_COUNT = 6
VENT_DEPTH = 5.0
LIP_THICKNESS = 2.0
LIP_OUTER_RADIUS = 45.0
CHAMFER_SIZE = 0.5
outer_radius = OUTER_DIAMETER / 2
offset = math.tan(math.radians(DRAFT_ANGLE_DEG)) * CAP_HEIGHT
outer_top_radius = outer_radius - offset
inner_radius = outer_radius - WALL_THICKNESS
inner_top_radius = outer_top_radius - WALL_THICKNESS
wall = s3d.revolve("CapWall", [(inner_radius, 0), (outer_radius, 0), (outer_top_radius, CAP_HEIGHT), (inner_top_radius, CAP_HEIGHT)])
lip = s3d.at(s3d.cylinder("TopLip", LIP_OUTER_RADIUS * 2, LIP_THICKNESS), z=CAP_HEIGHT)
s3d.join(wall, lip)