import sand3d as s3d

SIDE = 67.0
HEIGHT = 38.0
WALL = 1.75
CORNER_CHAMFER = 5.0
BOTTOM = WALL
OPENING_WIDTH = 22.26
OPENING_HEIGHT = 5.224
OPENING_BOTTOM = 27.136
BEVEL_WIDTH = 1.0
BEVEL_ANGLE = 30.0

tray = s3d.extrude("Tray", s3d.rect(SIDE, SIDE, chamfer=CORNER_CHAMFER), HEIGHT)
inner_side = SIDE - 2 * WALL
inner_corner = CORNER_CHAMFER - WALL
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(inner_side, inner_side, chamfer=inner_corner), HEIGHT), z=BOTTOM)
s3d.cut(tray, cavity)
s3d.delete(cavity)
slot_z = OPENING_BOTTOM + OPENING_HEIGHT / 2
slot_depth = WALL * 4
front_slot = s3d.at(s3d.box("HandleSlot", OPENING_WIDTH, slot_depth, OPENING_HEIGHT), z=slot_z)
front_tools = [s3d.transform(s3d.copy(front_slot), y=y) for y in (-SIDE / 2, SIDE / 2)]
s3d.cut(tray, front_tools)
s3d.delete(front_slot)
s3d.delete(front_tools[0])
s3d.delete(front_tools[1])
side_slot = s3d.at(s3d.box("SideHandleSlot", slot_depth, OPENING_WIDTH, OPENING_HEIGHT), z=slot_z)
side_tools = [s3d.transform(s3d.copy(side_slot), x=x) for x in (-SIDE / 2, SIDE / 2)]
s3d.cut(tray, side_tools)
s3d.delete(side_slot)
s3d.delete(side_tools[0])
s3d.delete(side_tools[1])
s3d.chamfer(tray, BEVEL_WIDTH, angle=BEVEL_ANGLE)