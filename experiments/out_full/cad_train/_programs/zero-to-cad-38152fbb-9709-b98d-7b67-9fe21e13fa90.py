import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 12.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
KNOB_HEIGHT = 40.0
TOP_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 25.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = WALL_THICKNESS + 0.5
MID_RIB_HEIGHT = 4.0
MID_RIB_THICKNESS = 2.0
TOP_FLANGE_EXTRA = 5.0
TOP_FLANGE_THICKNESS = 2.0
CUTTER_DEPTH = KNOB_HEIGHT + TOP_FLANGE_THICKNESS + MID_RIB_HEIGHT

# Revolve section, with eight equal angular samples approximating the source quarter-circle fillet.
body_profile = [
    (INNER_RADIUS, 0),
    (INNER_RADIUS, KNOB_HEIGHT),
    (OUTER_RADIUS - TOP_FILLET_RADIUS, KNOB_HEIGHT),
    (29.20, 39.98),
    (29.38, 39.92),
    (29.56, 39.83),
    (29.71, 39.71),
    (29.83, 39.56),
    (29.92, 39.38),
    (29.98, 39.20),
    (OUTER_RADIUS, KNOB_HEIGHT - TOP_FILLET_RADIUS),
    (OUTER_RADIUS, 0),
]
body = s3d.revolve("MainBody", body_profile)
rib = s3d.tube("MidRib", 2 * (OUTER_RADIUS + MID_RIB_THICKNESS), 2 * (OUTER_RADIUS - MID_RIB_THICKNESS), MID_RIB_HEIGHT)
rib = s3d.at(rib, z=(KNOB_HEIGHT - MID_RIB_HEIGHT) / 2)
s3d.join(body, rib)
flange = s3d.cylinder("TopFlange", 2 * (OUTER_RADIUS + TOP_FLANGE_EXTRA), TOP_FLANGE_THICKNESS)
flange = s3d.at(flange, z=KNOB_HEIGHT - TOP_FLANGE_THICKNESS / 2)
s3d.join(body, flange)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
keyway = s3d.box("KeywayCutter", OUTER_RADIUS * 2, KEYWAY_WIDTH, KEYWAY_DEPTH)
keyway = s3d.at(keyway, x=OUTER_RADIUS, z=KNOB_HEIGHT / 2)
s3d.cut(body, keyway)