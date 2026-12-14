import sand3d as s3d
import math

CAP_OUTER_DIA = 50.0
CAP_WALL_THICKNESS = 3.0
CAP_HEIGHT = 30.0
SHOULDER_RADIUS = 0.5
SNAP_LIP_HEIGHT = 4.0
SNAP_LIP_THICKNESS = 2.0
HOLE_DIAMETER = 3.2
HOLE_PITCH_RADIUS = 15.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 2.5

inner_radius = CAP_OUTER_DIA / 2 - CAP_WALL_THICKNESS
outer_radius = CAP_OUTER_DIA / 2
fillet_start_z = CAP_HEIGHT - SHOULDER_RADIUS
profile = [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, CAP_HEIGHT - SNAP_LIP_HEIGHT),
    (inner_radius + SNAP_LIP_THICKNESS, CAP_HEIGHT - SNAP_LIP_HEIGHT),
    (inner_radius + SNAP_LIP_THICKNESS, fillet_start_z),
    s3d.arc(center=(inner_radius + SNAP_LIP_THICKNESS - SHOULDER_RADIUS, fillet_start_z), r=SHOULDER_RADIUS, start=0, end=90),
    (inner_radius + SHOULDER_RADIUS, CAP_HEIGHT),
    s3d.arc(center=(inner_radius + SHOULDER_RADIUS, fillet_start_z), r=SHOULDER_RADIUS, start=90, end=180),
    (inner_radius, 0),
]
cap = s3d.revolve("cap", profile)
