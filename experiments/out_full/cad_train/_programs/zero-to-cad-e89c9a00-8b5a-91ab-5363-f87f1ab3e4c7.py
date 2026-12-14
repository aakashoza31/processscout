import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 5.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 6
SLOT_MARGIN = 5.0
HOLE_RADIUS = 3.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_COLS = 3
HOLE_ROWS = 2
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=PLATE_THICKNESS)
boss_x = PLATE_WIDTH / 2 - BOSS_RADIUS - 5
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=boss_x, z=PLATE_THICKNESS / 2)
s3d.join(plate, boss)
slot_spacing = (PLATE_DEPTH - 2 * SLOT_MARGIN - SLOT_WIDTH) / (SLOT_COUNT - 1)
slot_frames = s3d.grid(SLOT_COUNT, 1, slot_spacing).move(y=-PLATE_DEPTH / 2 + PLATE_THICKNESS / 2)
slot_tool = s3d.box("slot cutter", SLOT_LENGTH - SLOT_WIDTH, PLATE_THICKNESS * 3, SLOT_WIDTH)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames, z=PLATE_THICKNESS / 2))
end_frames = slot_frames.move(x=-(SLOT_LENGTH-SLOT_WIDTH)/2)
end_tool = s3d.at(s3d.cylinder("slot end", SLOT_WIDTH, PLATE_THICKNESS * 3), rx=90)
s3d.cut(plate, s3d.at(end_tool, on=end_frames, z=PLATE_THICKNESS / 2))
other_frames = slot_frames.move(x=(SLOT_LENGTH-SLOT_WIDTH)/2)
end_tool = s3d.at(s3d.cylinder("other slot end", SLOT_WIDTH, PLATE_THICKNESS * 3), rx=90)
s3d.cut(plate, s3d.at(end_tool, on=other_frames, z=PLATE_THICKNESS / 2))
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=boss_x)
s3d.hole(plate, 2 * HOLE_RADIUS, on=holes)
s3d.chamfer(plate, CHAMFER_SIZE, edges="boss.top")