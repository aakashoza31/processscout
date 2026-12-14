import sand3d as s3d
import math

CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
CLIP_THICKNESS = 4.0
TOP_RADIUS = 8.0
SNAP_RIDGE_WIDTH = 40.0
SNAP_RIDGE_THICKNESS = 2.0
SNAP_RIDGE_HEIGHT = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 14.0
HOLE_COUNT = 3
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.5

half_len = CLIP_LENGTH / 2
half_wid = CLIP_WIDTH / 2
arc_center_y = -89.0
arc_radius = math.sqrt(40.0 ** 2 + 96.0 ** 2)
right_angle = math.degrees(math.atan2(96.0, 40.0))
left_angle = math.degrees(math.atan2(96.0, -40.0))
base = s3d.extrude("Clip", s3d.poly([
    (-half_len + FILLET_RADIUS, -half_wid),
    (half_len - FILLET_RADIUS, -half_wid),
    s3d.arc(center=(half_len - FILLET_RADIUS, -half_wid + FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (half_len, half_wid - TOP_RADIUS),
    s3d.arc(center=(0, arc_center_y), r=arc_radius, start=right_angle, end=left_angle),
    (-half_len, -half_wid + FILLET_RADIUS),
    s3d.arc(center=(-half_len + FILLET_RADIUS, -half_wid + FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
]), CLIP_THICKNESS)
ridge = s3d.at(s3d.extrude("SnapRidge", s3d.rect(SNAP_RIDGE_WIDTH, SNAP_RIDGE_THICKNESS, chamfer=CHAMFER_DISTANCE), SNAP_RIDGE_HEIGHT), z=CLIP_THICKNESS)
s3d.join(base, ridge)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((x, 0, CLIP_THICKNESS / 2), normal=(0, 1, 0)) for x in (-HOLE_SPACING, 0, HOLE_SPACING)])