import sand3d as s3d
import math

CLAMP_HEIGHT = 80.0
BASE_RADIUS = 30.0
TOP_RADIUS = 10.0
BODY_THICKNESS = 5.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 8.0
SET_SCREW_HEAD_DEPTH = 3.0
MOUNTING_HOLE_COUNTERBORE_DIAMETER = 10.0
MOUNTING_HOLE_COUNTERBORE_DEPTH = 4.0
BASE_CHAMFER = 2.0
MOUNTING_HEIGHT_RATIO = 0.6

cone_slope = (BASE_RADIUS - TOP_RADIUS) / CLAMP_HEIGHT
outer = s3d.revolve("Clamp body", [(0, 0), (BASE_RADIUS - BASE_CHAMFER, 0), (BASE_RADIUS - cone_slope * BASE_CHAMFER, BASE_CHAMFER), (TOP_RADIUS, CLAMP_HEIGHT), (0, CLAMP_HEIGHT)])
top_disk = s3d.at(s3d.cylinder("Top disk", TOP_RADIUS * 2, BODY_THICKNESS), z=CLAMP_HEIGHT - BODY_THICKNESS / 2)
outer = s3d.join(outer, top_disk)
inner_base_z = BODY_THICKNESS
inner_top_z = CLAMP_HEIGHT - BODY_THICKNESS - BODY_THICKNESS / 2
shell_radial_offset = BODY_THICKNESS * math.sqrt(1 + cone_slope ** 2)
inner_base_radius = BASE_RADIUS - cone_slope * inner_base_z - shell_radial_offset
inner_top_radius = BASE_RADIUS - cone_slope * inner_top_z - shell_radial_offset
cavity = s3d.revolve("Interior cavity", [(0, inner_base_z), (inner_base_radius, inner_base_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
outer = s3d.cut(outer, cavity)
s3d.hole(outer, SET_SCREW_DIAMETER)
s3d.hole(outer, SET_SCREW_HEAD_DIAMETER, depth=SET_SCREW_HEAD_DEPTH)
outer_radius_at_mount = BASE_RADIUS - (BASE_RADIUS - TOP_RADIUS) * MOUNTING_HEIGHT_RATIO
s3d.hole(outer, MOUNTING_HOLE_COUNTERBORE_DIAMETER, on=s3d.Frame((outer_radius_at_mount, 0, 0)), depth=MOUNTING_HOLE_COUNTERBORE_DEPTH)