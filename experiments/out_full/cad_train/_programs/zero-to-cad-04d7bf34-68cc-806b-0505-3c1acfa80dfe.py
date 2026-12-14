import sand3d as s3d

KNOB_BASE_RADIUS = 20.0
KNOB_TOP_RADIUS = 18.0
KNOB_HEIGHT = 15.0
RIM_HEIGHT = 3.0
LED_CAVITY_RADIUS = 4.0
LED_CAVITY_DEPTH = 5.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 6.0
VENT_COLUMNS = 8
WALL_THICKNESS = KNOB_BASE_RADIUS - KNOB_TOP_RADIUS
CHAMFER_DISTANCE = 0.8

knob = s3d.cylinder("Knob", 2 * KNOB_BASE_RADIUS, KNOB_HEIGHT - RIM_HEIGHT)
upper_section = s3d.at(s3d.cylinder("upper section", 2 * KNOB_TOP_RADIUS, RIM_HEIGHT), z=KNOB_HEIGHT - RIM_HEIGHT)
s3d.join(knob, upper_section)
s3d.hole(knob, 2 * LED_CAVITY_RADIUS, depth=LED_CAVITY_DEPTH, on=knob.face("top"))
slot_center_radius = KNOB_TOP_RADIUS - WALL_THICKNESS / 2
slot_extrusion_height = KNOB_TOP_RADIUS + 5
slot_center_z = KNOB_HEIGHT / 2
slot_extra_depth = 2.0
vent = s3d.extrude("vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), slot_extrusion_height + slot_extra_depth)
vent = s3d.at(vent, z=slot_center_z + slot_extrusion_height / 2 - (slot_extrusion_height + slot_extra_depth) / 2)
vents = s3d.at(vent, on=s3d.ring(VENT_COLUMNS, slot_center_radius))
s3d.cut(knob, vents)
s3d.chamfer(knob, CHAMFER_DISTANCE, edges="top")