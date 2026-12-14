import sand3d as s3d
import math

BODY_LENGTH = 80.0
BODY_HEIGHT = 50.0
BODY_THICKNESS = 10.0
ARC_RADIUS = 15.0
VENT_SLOT_WIDTH = 20.0
VENT_SLOT_HEIGHT = 5.0
VENT_SLOT_OFFSET_Y = 20.0
INLET_DIAMETER = 12.0
INLET_LENGTH = 20.0
CHAMFER_DIST = 1.0

profile_center_x = BODY_LENGTH / 2
profile_center_y = BODY_HEIGHT + (ARC_RADIUS ** 2 - (BODY_LENGTH / 2) ** 2) / (2 * ARC_RADIUS)
profile_circle_radius = math.sqrt(profile_center_x ** 2 + (BODY_HEIGHT - profile_center_y) ** 2)
profile_start_angle = math.atan2(BODY_HEIGHT - profile_center_y, BODY_LENGTH - profile_center_x)
profile_mid_angle = (profile_start_angle + math.pi - profile_start_angle) / 2
arc_midpoint = (profile_center_x + profile_circle_radius * math.cos(profile_mid_angle), profile_center_y + profile_circle_radius * math.sin(profile_mid_angle))
profile = s3d.poly([(0, 0), (BODY_LENGTH, 0), (BODY_LENGTH, BODY_HEIGHT), s3d.arc(through=arc_midpoint, to=(0, BODY_HEIGHT))])
body = s3d.extrude("Body", profile, BODY_THICKNESS)
vent = s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, BODY_THICKNESS + 2 * CHAMFER_DIST)
vent = s3d.at(vent, x=profile_center_x, y=VENT_SLOT_OFFSET_Y, z=BODY_THICKNESS / 2 - CHAMFER_DIST)
body = s3d.cut(body, vent)
inlet = s3d.cylinder("Inlet", INLET_DIAMETER, INLET_LENGTH)
inlet = s3d.at(inlet, x=profile_center_x + BODY_THICKNESS / 2, y=BODY_HEIGHT / 2)
body = s3d.join(body, inlet)
body = s3d.chamfer(body, CHAMFER_DIST)