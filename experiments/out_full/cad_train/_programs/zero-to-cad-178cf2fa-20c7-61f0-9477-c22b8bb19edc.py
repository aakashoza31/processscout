import sand3d as s3d
import math

COVER_DIAMETER = 80
COVER_THICKNESS = 10
FLANGE_OUTER_DIAMETER = 95
FLANGE_HEIGHT = 5
WALL_THICKNESS = 2
SCREW_HEAD_DIAMETER = 12
COUNTERSINK_DIAMETER = 16
COUNTERSINK_ANGLE = 82
COUNTERSINK_DEPTH = 5
NUT_FLAT_DIAMETER = 20
NUT_THICKNESS = 5
RIB_WIDTH = 8
RIB_HEIGHT = FLANGE_HEIGHT
RIB_THICKNESS = 2
RIB_COUNT = 8

cover_radius = COVER_DIAMETER / 2
flange_outer_radius = FLANGE_OUTER_DIAMETER / 2
rib_radius = (cover_radius + flange_outer_radius) / 2
profile_height = COVER_THICKNESS + FLANGE_HEIGHT
cavity_radius = cover_radius - WALL_THICKNESS
cavity_flange_radius = flange_outer_radius - WALL_THICKNESS
boolean_overlap = WALL_THICKNESS / 2
countersink_radius = COUNTERSINK_DIAMETER / 2
screw_head_radius = SCREW_HEAD_DIAMETER / 2
countersink_slope = math.tan(math.radians(COUNTERSINK_ANGLE / 2))
countersink_cone_height = (countersink_radius - screw_head_radius) / countersink_slope
countersink_bottom_z = profile_height - countersink_cone_height
hole_bottom_z = profile_height - COUNTERSINK_DEPTH

base = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
s3d.join(base, s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_HEIGHT), z=COVER_THICKNESS))
s3d.cut(base, s3d.at(s3d.cylinder("inner lower", 2 * cavity_radius, COVER_THICKNESS - WALL_THICKNESS), z=WALL_THICKNESS))
s3d.cut(base, s3d.at(s3d.cylinder("inner upper", 2 * cavity_flange_radius, FLANGE_HEIGHT - WALL_THICKNESS + boolean_overlap), z=COVER_THICKNESS))
s3d.cut(base, s3d.at(s3d.cylinder("hole", SCREW_HEAD_DIAMETER, COUNTERSINK_DEPTH + boolean_overlap), z=hole_bottom_z - boolean_overlap))
s3d.cut(base, s3d.at(s3d.cone("sink", SCREW_HEAD_DIAMETER, countersink_cone_height + boolean_overlap, d2=COUNTERSINK_DIAMETER), z=countersink_bottom_z - boolean_overlap))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius), z=profile_height)
s3d.join(base, ribs)
