import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_INNER_RADIUS = 20.0
KNOB_HEIGHT = 45.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 20.0
LATTICE_HOLE_RADIUS = 1.5
LATTICE_SPACING = 8.0
CAP_THICKNESS = 4.0
CAP_HEIGHT = 12.0
SNAP_TAB_WIDTH = 6.0
SNAP_TAB_HEIGHT = 3.0
CHAMFER_SIZE = 0.8

BODY_HEIGHT = KNOB_HEIGHT - CAP_HEIGHT
NX = int((2 * KNOB_OUTER_RADIUS) // LATTICE_SPACING) + 1
NY = int((KNOB_HEIGHT - CAP_HEIGHT) // LATTICE_SPACING) + 1
CAP_INNER_RADIUS = KNOB_OUTER_RADIUS - CAP_THICKNESS
CAP_Z = KNOB_HEIGHT - CAP_HEIGHT

body = s3d.extrude("knob", s3d.circle(2 * KNOB_OUTER_RADIUS), BODY_HEIGHT)
s3d.hole(body, 2 * LATTICE_HOLE_RADIUS, on=s3d.grid(NX, NY, LATTICE_SPACING, LATTICE_SPACING))
center = s3d.at(s3d.extrude("raised center", s3d.circle(2 * KNOB_INNER_RADIUS), CAP_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, center)
cap_center = s3d.at(s3d.extrude("cap center", s3d.circle(2 * KNOB_INNER_RADIUS), CAP_HEIGHT), z=CAP_Z)
s3d.join(body, cap_center)
cap_ring = s3d.extrude("cap ring", s3d.circle(2 * KNOB_OUTER_RADIUS), CAP_HEIGHT)
s3d.hole(cap_ring, 2 * CAP_INNER_RADIUS)
s3d.at(cap_ring, z=CAP_Z)
s3d.join(body, cap_ring)
shaft = s3d.at(s3d.extrude("shaft", s3d.circle(2 * SHAFT_RADIUS), SHAFT_HEIGHT, taper=CHAMFER_SIZE / SHAFT_RADIUS), z=KNOB_HEIGHT)
s3d.join(body, shaft)