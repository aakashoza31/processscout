import sand3d as s3d
LID_WIDTH = 80.0
LID_DEPTH = 70.0
LID_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
EDGE_BEVEL = 1.0
HEX_RADIUS = 5.0
HEX_SPACING = 20.0
HEX_ROWS = 3
HEX_COLS = 4
FIX_HOLE_OFFSET = 15.0
FIX_HOLE_DIAMETER = 3.3
FIX_CBORE_DIAMETER = 5.8
FIX_CBORE_DEPTH = 2.0

plate = s3d.extrude("lid", s3d.rect(LID_WIDTH, LID_DEPTH, chamfer=EDGE_BEVEL), LID_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=LID_THICKNESS)
s3d.join(plate, boss)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, HEX_RADIUS * 2), LID_THICKNESS + BOSS_HEIGHT)
row_pitch = HEX_SPACING * 3**0.5 / 2
s3d.cut(plate, s3d.at(s3d.copy(hex_tool), on=s3d.grid(HEX_COLS, 1, HEX_SPACING).move(y=-row_pitch)))
s3d.cut(plate, s3d.at(s3d.copy(hex_tool), on=s3d.grid(HEX_COLS, 1, HEX_SPACING).move(x=HEX_SPACING / 2)))
s3d.cut(plate, s3d.at(s3d.copy(hex_tool), on=s3d.grid(HEX_COLS, 1, HEX_SPACING).move(y=row_pitch)))
s3d.delete(hex_tool)
fix_frames = s3d.grid(2, 1, LID_WIDTH - 2 * FIX_HOLE_OFFSET)
s3d.hole(plate, FIX_HOLE_DIAMETER, on=fix_frames, cbore=(FIX_CBORE_DIAMETER, FIX_CBORE_DEPTH))