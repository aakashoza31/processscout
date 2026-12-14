import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 45.0
WALL_THICKNESS = 4.0
PILOT_PIN_RADIUS = 3.0
PILOT_PIN_LENGTH = 12.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 12.0
SLOT_DEPTH = WALL_THICKNESS * 2
CHAMFER_SIZE = 1.0

inner_radius = OUTER_RADIUS - WALL_THICKNESS
cavity_height = KNOB_HEIGHT - 2 * WALL_THICKNESS
knob = s3d.at(s3d.cylinder("Knob", 2 * OUTER_RADIUS, KNOB_HEIGHT), z=PILOT_PIN_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * inner_radius, cavity_height), z=WALL_THICKNESS + PILOT_PIN_LENGTH)
s3d.cut(knob, cavity)
pin = s3d.at(s3d.cylinder("PilotPin", 2 * PILOT_PIN_RADIUS, PILOT_PIN_LENGTH), z=0)
s3d.join(knob, pin)
slot_radius = OUTER_RADIUS - WALL_THICKNESS / 2
slot_tool = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT)
slot_frames = s3d.ring(4, slot_radius).move(z=KNOB_HEIGHT / 2 + PILOT_PIN_LENGTH)
s3d.cut(knob, s3d.at(slot_tool, on=slot_frames))
s3d.chamfer(knob, CHAMFER_SIZE, edges="cut")