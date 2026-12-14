import sand3d as s3d
import math

OUTER_DIAMETER = 70.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 4.0
TOP_FILLET_RADIUS = 3.0
BOTTOM_CHAMFER = 0.5
GROOVE_CENTER_Z = 15.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.0
SIDE_SLOT_WIDTH = 6.0
SIDE_SLOT_HEIGHT = 10.0
KNOB_CLEARANCE_DIAM = 20.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
knob_clearance_radius = KNOB_CLEARANCE_DIAM / 2
bottom_plate_height = WALL_THICKNESS
top_plate_bottom = HOUSING_HEIGHT - WALL_THICKNESS
top_fillet_center_z = HOUSING_HEIGHT - TOP_FILLET_RADIUS
bottom_outer_radius = outer_radius - BOTTOM_CHAMFER

housing = s3d.revolve("housing", [
    (knob_clearance_radius, 0),
    (bottom_outer_radius, 0),
    (outer_radius, BOTTOM_CHAMFER),
    (outer_radius, top_fillet_center_z),
    s3d.arc(center=(outer_radius - TOP_FILLET_RADIUS, top_fillet_center_z), r=TOP_FILLET_RADIUS, start=0, end=90),
    (knob_clearance_radius, HOUSING_HEIGHT),
    (knob_clearance_radius, top_plate_bottom),
    (inner_radius, top_plate_bottom),
    (inner_radius, bottom_plate_height),
    (knob_clearance_radius, bottom_plate_height),
    (knob_clearance_radius, 0),
])