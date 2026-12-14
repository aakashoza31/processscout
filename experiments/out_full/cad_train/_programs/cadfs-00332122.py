import sand3d as s3d
import math

HEIGHT = 75.35
BODY_RADIUS = 17.45
SHOULDER_START_Z = 44.93
NECK_RADIUS = 10.14
SHOULDER_END_Z = 56.72
NECK_TOP_Z = 69.92
WALL_THICKNESS = 2.54

shoulder_dr = NECK_RADIUS - BODY_RADIUS
shoulder_dz = SHOULDER_END_Z - SHOULDER_START_Z
shoulder_length = math.hypot(shoulder_dr, shoulder_dz)
offset_r = -shoulder_dz / shoulder_length * WALL_THICKNESS
offset_z = shoulder_dr / shoulder_length * WALL_THICKNESS
inner_body_radius = BODY_RADIUS - WALL_THICKNESS
inner_neck_radius = NECK_RADIUS - WALL_THICKNESS
shoulder_slope = shoulder_dz / shoulder_dr
inner_shoulder_start_z = SHOULDER_START_Z + offset_z + (inner_body_radius - (BODY_RADIUS + offset_r)) * shoulder_slope
inner_shoulder_end_z = SHOULDER_START_Z + offset_z + (inner_neck_radius - (BODY_RADIUS + offset_r)) * shoulder_slope

shell = s3d.revolve("Revolved shell", [
    (BODY_RADIUS, 0),
    (BODY_RADIUS, SHOULDER_START_Z),
    (NECK_RADIUS, SHOULDER_END_Z),
    (NECK_RADIUS, NECK_TOP_Z),
    (inner_neck_radius, NECK_TOP_Z),
    (inner_neck_radius, inner_shoulder_end_z),
    (inner_body_radius, inner_shoulder_start_z),
    (inner_body_radius, WALL_THICKNESS),
])