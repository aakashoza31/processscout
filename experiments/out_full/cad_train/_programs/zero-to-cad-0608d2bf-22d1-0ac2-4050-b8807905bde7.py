import sand3d as s3d

LEG_LENGTH = 80.0
LEG_THICKNESS = 5.0
BRACKET_DEPTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
BOSS_RADIUS = 3.0
BOSS_HEIGHT = BRACKET_DEPTH - 1.0
PIN_DIAMETER = 2.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 30.0
POCKET_DEPTH = 2.0
POCKET_WIDTH = 8.0
POCKET_LENGTH = 20.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 3.0
INNER_POCKET_W = 10.0
INNER_POCKET_H = 5.0
INNER_POCKET_D = 5.0
TOP_GROOVE_W = 15.0
TOP_GROOVE_H = 5.0
TOP_GROOVE_D = 2.0

bar_span = LEG_LENGTH + LEG_THICKNESS
cutter_clearance = LEG_THICKNESS
through_depth = BRACKET_DEPTH + 2 * cutter_clearance
boss_pin_depth = BOSS_HEIGHT + cutter_clearance
result = s3d.box("bracket", bar_span, LEG_THICKNESS, BRACKET_DEPTH)
result = s3d.at(result, y=-bar_span/2+LEG_THICKNESS/2)
bar_y = s3d.box("vertical_bar", LEG_THICKNESS, bar_span, BRACKET_DEPTH)
bar_y = s3d.at(bar_y, x=-bar_span/2+LEG_THICKNESS/2)
result = s3d.join(result, bar_y)
s3d.hole(result, HOLE_DIAMETER, depth=through_depth, on=(-bar_span/2+HOLE_OFFSET, -bar_span/2+LEG_THICKNESS/2))
s3d.hole(result, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=(-bar_span/2+HOLE_OFFSET, -bar_span/2+LEG_THICKNESS/2), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(result, HOLE_DIAMETER, depth=through_depth, on=(-bar_span/2+LEG_THICKNESS/2, -bar_span/2+HOLE_OFFSET))
inner = s3d.box("inner_pocket_tool", INNER_POCKET_D, INNER_POCKET_W, INNER_POCKET_H)
inner = s3d.at(inner, x=-bar_span/2+LEG_THICKNESS-INNER_POCKET_D/2, y=-bar_span/2+HOLE_OFFSET+10, z=(BRACKET_DEPTH-INNER_POCKET_H)/2)
result = s3d.cut(result, inner)
slot_x = s3d.box("slot_tool_x", SLOT_LENGTH, LEG_THICKNESS+cutter_clearance, SLOT_WIDTH)
slot_x = s3d.at(slot_x, x=-bar_span/2+LEG_LENGTH/2, y=-bar_span/2, z=(BRACKET_DEPTH-SLOT_WIDTH)/2)
result = s3d.cut(result, slot_x)
slot_y = s3d.box("slot_tool_y", LEG_THICKNESS+cutter_clearance, SLOT_WIDTH, SLOT_LENGTH)
slot_y = s3d.at(slot_y, x=-bar_span/2, y=-bar_span/2+LEG_LENGTH/2, z=(BRACKET_DEPTH-SLOT_LENGTH)/2)
result = s3d.cut(result, slot_y)
pocket_x = s3d.box("pocket_tool_x", POCKET_LENGTH, POCKET_DEPTH+cutter_clearance, POCKET_WIDTH)
pocket_x = s3d.at(pocket_x, x=-bar_span/2+LEG_LENGTH-POCKET_LENGTH/2, y=-bar_span/2+LEG_THICKNESS/2, z=(BRACKET_DEPTH-POCKET_WIDTH)/2)
result = s3d.cut(result, pocket_x)
pocket_y = s3d.box("pocket_tool_y", POCKET_DEPTH+cutter_clearance, POCKET_WIDTH, POCKET_LENGTH)
pocket_y = s3d.at(pocket_y, x=-bar_span/2+LEG_THICKNESS/2, y=-bar_span/2+LEG_LENGTH-POCKET_LENGTH/2, z=(BRACKET_DEPTH-POCKET_LENGTH)/2)
result = s3d.cut(result, pocket_y)
groove = s3d.box("top_groove_tool", TOP_GROOVE_W, TOP_GROOVE_H, TOP_GROOVE_D+cutter_clearance)
groove = s3d.at(groove, x=-bar_span/2+LEG_LENGTH/2, y=-bar_span/2+LEG_THICKNESS/2, z=BRACKET_DEPTH-TOP_GROOVE_D/2-(TOP_GROOVE_D+cutter_clearance)/2)
result = s3d.cut(result, groove)
boss = s3d.cylinder("boss", 2*BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, x=-bar_span/2+LEG_THICKNESS/2, y=-bar_span/2+LEG_THICKNESS/2)
result = s3d.join(result, boss)
s3d.hole(result, PIN_DIAMETER, depth=boss_pin_depth, on=(-bar_span/2+LEG_THICKNESS/2, -bar_span/2+LEG_THICKNESS/2))