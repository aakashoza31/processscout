import sand3d as s3d
import math

CAP_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 4.0
RIB_DEPTH = WALL_THICKNESS
RIB_OVERLAP = 0.5
RIB_COUNT = 12
CHAMFER_ANGLE_DEG = 30.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_RADIUS = 15.0
MOUNT_HOLE_COUNT = 4

outer_radius = CAP_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
chamfer_distance = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
chamfer_start_z = CAP_HEIGHT - chamfer_distance
top_outer_radius = outer_radius - chamfer_distance
rib_radial_length = RIB_DEPTH + RIB_OVERLAP
rib_center_radius = CAP_DIAMETER / 2 - RIB_DEPTH / 2 - RIB_OVERLAP + rib_radial_length / 2

cap = s3d.revolve("Cap", [(inner_radius, 0), (outer_radius, 0), (outer_radius, chamfer_start_z), (top_outer_radius, CAP_HEIGHT), (inner_radius, CAP_HEIGHT)])
ribs = s3d.at(s3d.box("Rib", rib_radial_length, RIB_HEIGHT, RIB_WIDTH), z=CAP_HEIGHT / 2, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(cap, ribs)