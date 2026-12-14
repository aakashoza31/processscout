import sand3d as s3d

KNOB_RADIUS = 25.0
KNOB_HEIGHT = 45.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
SIDE_CUT_DEPTH = 6.0
SIDE_CUT_WIDTH = 20.0
TOP_CHAMFER = 2.0
BOSS_HOLE_DIAMETER = 5.0
SLOT_DEPTH = 4.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 30.0

body_height = KNOB_HEIGHT - BOSS_HEIGHT
boss_hole_radius = BOSS_HOLE_DIAMETER / 2
top_radius_after_chamfer = BOSS_RADIUS - TOP_CHAMFER
hole_radius_after_chamfer = boss_hole_radius + TOP_CHAMFER
cutter_extra_depth = KNOB_RADIUS

knob = s3d.revolve("knob_body", [
    (boss_hole_radius, 0),
    (KNOB_RADIUS, 0),
    (KNOB_RADIUS, body_height),
    (BOSS_RADIUS, KNOB_HEIGHT - TOP_CHAMFER),
    (top_radius_after_chamfer, KNOB_HEIGHT),
    (hole_radius_after_chamfer, KNOB_HEIGHT),
    (boss_hole_radius, KNOB_HEIGHT - TOP_CHAMFER),
    (boss_hole_radius, 0),
])
side_cutter_total_depth = SIDE_CUT_DEPTH + cutter_extra_depth
side_cutter_center_x = KNOB_RADIUS - SIDE_CUT_DEPTH / 2 + cutter_extra_depth / 2
side_tool = s3d.at(s3d.box("side_cutter", side_cutter_total_depth, SIDE_CUT_WIDTH, KNOB_HEIGHT), x=side_cutter_center_x, z=-KNOB_HEIGHT / 2)
slot_cutter_total_depth = SLOT_DEPTH + cutter_extra_depth
slot_cutter_center_x = KNOB_RADIUS - SLOT_DEPTH / 2 + cutter_extra_depth / 2
slot_tool = s3d.at(s3d.box("slot_cutter", slot_cutter_total_depth, SLOT_WIDTH, SLOT_HEIGHT), x=slot_cutter_center_x, z=-SLOT_HEIGHT / 2)
s3d.cut(knob, side_tool, slot_tool)