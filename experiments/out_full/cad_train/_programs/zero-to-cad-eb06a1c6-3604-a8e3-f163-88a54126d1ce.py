import sand3d as s3d
import math

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
HOLE_SPACING = 20.0
HOLE_COUNT = 4
HOLE_CLEARANCE_DIAMETER = 5.5
RIB_THICKNESS = 4.0
RIB_BASE_WIDTH = 30.0
RIB_HEIGHT = 20.0
RIB_TAPER_ANGLE = 30.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8

rib_top = RIB_HEIGHT + RIB_BASE_WIDTH / 2 * math.tan(math.radians(RIB_TAPER_ANGLE))
arc_center_z = (rib_top * rib_top - RIB_HEIGHT * RIB_HEIGHT - (RIB_BASE_WIDTH / 2) ** 2) / (2 * (rib_top - RIB_HEIGHT))
arc_radius = rib_top - arc_center_z
right_angle = math.degrees(math.atan2(RIB_HEIGHT - arc_center_z, RIB_BASE_WIDTH / 2))
left_angle = math.degrees(math.atan2(RIB_HEIGHT - arc_center_z, -RIB_BASE_WIDTH / 2))

plate = s3d.extrude("bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(2, 2, BRACKET_WIDTH - 2 * PLATE_THICKNESS, BRACKET_HEIGHT - 2 * PLATE_THICKNESS))
s3d.hole(plate, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
rib_profile = s3d.poly([(-RIB_BASE_WIDTH / 2, 0), (RIB_BASE_WIDTH / 2, 0), s3d.arc(center=(0, arc_center_z), r=arc_radius, start=right_angle, end=left_angle)])
rib = s3d.extrude("front rib", rib_profile, RIB_THICKNESS)
rib = s3d.at(rib, rx=90, y=-RIB_THICKNESS)
s3d.chamfer(rib, CHAMFER_DISTANCE, angle=30)
s3d.join(plate, rib)