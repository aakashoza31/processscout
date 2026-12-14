import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 10.0
WALL_THICKNESS = 2.0
GRIP_RECESS_DEPTH = 3.0
GRIP_RECESS_RADIUS = KNOB_OUTER_RADIUS - WALL_THICKNESS - 1.0
EDGE_FILLET_RADIUS = 1.5
SLOT_WIDTH = 2.0
SLOT_LENGTH = GRIP_RECESS_RADIUS * 1.8

body = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="top")
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=KNOB_HEIGHT)
s3d.join(body, shaft)
inner_radius = KNOB_OUTER_RADIUS - WALL_THICKNESS
inner_shaft_radius = SHAFT_RADIUS - WALL_THICKNESS
inner_body_height = KNOB_HEIGHT - 2 * WALL_THICKNESS
inner_shaft_height = SHAFT_LENGTH - WALL_THICKNESS
inner_body = s3d.at(s3d.cylinder("Body cavity", 2 * inner_radius, inner_body_height), z=WALL_THICKNESS)
inner_shaft = s3d.at(s3d.cylinder("Shaft cavity", 2 * inner_shaft_radius, inner_shaft_height), z=KNOB_HEIGHT + WALL_THICKNESS)
s3d.join(inner_body, inner_shaft)
s3d.cut(body, inner_body)
pocket = s3d.at(s3d.cylinder("Grip recess", 2 * GRIP_RECESS_RADIUS, GRIP_RECESS_DEPTH), z=WALL_THICKNESS - GRIP_RECESS_DEPTH)
s3d.cut(body, pocket)
slots = s3d.extrude("Grip slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), GRIP_RECESS_DEPTH)
s3d.cut(body, s3d.at(slots, on=[s3d.Frame((GRIP_RECESS_RADIUS / 2, 0, WALL_THICKNESS - GRIP_RECESS_DEPTH)), s3d.Frame((0, GRIP_RECESS_RADIUS / 2, WALL_THICKNESS - GRIP_RECESS_DEPTH)), s3d.Frame((-GRIP_RECESS_RADIUS / 2, 0, WALL_THICKNESS - GRIP_RECESS_DEPTH)), s3d.Frame((0, -GRIP_RECESS_RADIUS / 2, WALL_THICKNESS - GRIP_RECESS_DEPTH))]))