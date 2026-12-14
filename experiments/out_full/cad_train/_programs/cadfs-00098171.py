import sand3d as s3d

PROFILE_WIDTH = 40.0
PROFILE_HEIGHT = 40.0
EXTRUSION_LENGTH = 100.0
OUTER_CORNER_RADIUS = 1.0
CENTRAL_HOLE_RADIUS = 1.82
SLOT_OPENING_WIDTH = 6.0
SLOT_NECK_DEPTH = 2.75
SLOT_CAVITY_WIDTH = 12.0
SLOT_CAVITY_DEPTH = 3.0

# The cross-section alternates between the outer square and each T-slot relief.
half_w = PROFILE_WIDTH / 2
half_h = PROFILE_HEIGHT / 2
neck_half = SLOT_OPENING_WIDTH / 2
cavity_half = SLOT_CAVITY_WIDTH / 2
slot_depth = SLOT_NECK_DEPTH + SLOT_CAVITY_DEPTH
profile = s3d.poly([
    (-half_w + OUTER_CORNER_RADIUS, -half_h),
    (-neck_half, -half_h), (-neck_half, -half_h + SLOT_NECK_DEPTH),
    (-cavity_half, -half_h + SLOT_NECK_DEPTH), (-cavity_half, -half_h + slot_depth),
    (cavity_half, -half_h + slot_depth), (cavity_half, -half_h + SLOT_NECK_DEPTH),
    (neck_half, -half_h + SLOT_NECK_DEPTH), (neck_half, -half_h),
    (half_w - OUTER_CORNER_RADIUS, -half_h),
    (half_w, -half_h + OUTER_CORNER_RADIUS),
    (half_w, -neck_half), (half_w - SLOT_NECK_DEPTH, -neck_half),
    (half_w - SLOT_NECK_DEPTH, -cavity_half), (half_w - slot_depth, -cavity_half),
    (half_w - slot_depth, cavity_half), (half_w - SLOT_NECK_DEPTH, cavity_half),
    (half_w - SLOT_NECK_DEPTH, neck_half), (half_w, neck_half),
    (half_w, half_h - OUTER_CORNER_RADIUS),
    (half_w - OUTER_CORNER_RADIUS, half_h),
    (neck_half, half_h), (neck_half, half_h - SLOT_NECK_DEPTH),
    (cavity_half, half_h - SLOT_NECK_DEPTH), (cavity_half, half_h - slot_depth),
    (-cavity_half, half_h - slot_depth), (-cavity_half, half_h - SLOT_NECK_DEPTH),
    (-neck_half, half_h - SLOT_NECK_DEPTH), (-neck_half, half_h),
    (-half_w + OUTER_CORNER_RADIUS, half_h),
    (-half_w, half_h - OUTER_CORNER_RADIUS),
    (-half_w, neck_half), (-half_w + SLOT_NECK_DEPTH, neck_half),
    (-half_w + SLOT_NECK_DEPTH, cavity_half), (-half_w + slot_depth, cavity_half),
    (-half_w + slot_depth, -cavity_half), (-half_w + SLOT_NECK_DEPTH, -cavity_half),
    (-half_w + SLOT_NECK_DEPTH, -neck_half), (-half_w, -neck_half),
])
body = s3d.extrude("Extrusion", profile, EXTRUSION_LENGTH)
s3d.hole(body, 2 * CENTRAL_HOLE_RADIUS)
s3d.fillet(body, OUTER_CORNER_RADIUS, edges="side")