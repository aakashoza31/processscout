import sand3d as s3d

OUTER_RADIUS = 45.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
PROTRUSION_RADIUS = 8.0
PROTRUSION_HEIGHT = 12.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.8
VENT_HOLE_DIAMETER = 3.0
VENT_ROWS = 3
VENT_COLS = 4
VENT_SPACING = 12.0
LIP_EXTRA = 2.0
LIP_HEIGHT = 4.0

body = s3d.extrude("Body", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
lip_straight_height = LIP_HEIGHT - CHAMFER_DISTANCE
lip = s3d.at(s3d.cylinder("Lip", 2 * (OUTER_RADIUS + LIP_EXTRA), lip_straight_height), z=HEIGHT)
lip_chamfer = s3d.at(s3d.cone("Lip chamfer", 2 * (OUTER_RADIUS + LIP_EXTRA), CHAMFER_DISTANCE, d2=2 * (OUTER_RADIUS + LIP_EXTRA - CHAMFER_DISTANCE)), z=HEIGHT + lip_straight_height)
s3d.join(body, lip, lip_chamfer)
cavity_depth = HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Cavity", 2 * INNER_RADIUS, cavity_depth), z=WALL_THICKNESS)
s3d.cut(body, cavity)
protrusion = s3d.at(s3d.cylinder("Protrusion", 2 * PROTRUSION_RADIUS, PROTRUSION_HEIGHT), z=WALL_THICKNESS)
s3d.join(body, protrusion)
s3d.soften(body, FILLET_RADIUS)
s3d.hole(body, VENT_HOLE_DIAMETER, depth=HEIGHT + LIP_HEIGHT + WALL_THICKNESS + LIP_HEIGHT + PROTRUSION_HEIGHT, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))