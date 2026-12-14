import sand3d as s3d
import math

COUPLER_LENGTH = 40.0
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 5.0
DRAFT_ANGLE_DEG = 0.3
WALL_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 4.0

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
rib_outer_radius = inner_radius + RIB_THICKNESS
delta_r = math.tan(math.radians(DRAFT_ANGLE_DEG)) * COUPLER_LENGTH
end_radius = outer_radius - delta_r

coupler = s3d.revolve("coupler", [
    (outer_radius, 0), (outer_radius, 10.0),
    (rib_outer_radius, 10.0), (rib_outer_radius, 10.0 + RIB_HEIGHT),
    (outer_radius, 10.0 + RIB_HEIGHT),
    (end_radius, COUPLER_LENGTH - WALL_CHAMFER),
    (end_radius - WALL_CHAMFER, COUPLER_LENGTH),
    (inner_radius + WALL_CHAMFER, COUPLER_LENGTH),
    (inner_radius, COUPLER_LENGTH - WALL_CHAMFER), (inner_radius, 0),
])

tool = s3d.cylinder("mount_hole_tool", MOUNT_HOLE_DIAMETER, OUTER_DIAMETER)
tool = s3d.at(tool, ry=90)
s3d.cut(coupler,
        s3d.at(s3d.copy(tool), z=COUPLER_LENGTH / 3),
        s3d.at(tool, z=2 * COUPLER_LENGTH / 3))