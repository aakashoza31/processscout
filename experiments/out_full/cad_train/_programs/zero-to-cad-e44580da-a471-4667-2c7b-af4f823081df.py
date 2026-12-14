import sand3d as s3d

BRACKET_THICKNESS = 12
BOTTOM_WIDTH = 60
BOTTOM_HEIGHT = 20
TOP_WIDTH = 70
TOP_HEIGHT = 25
SLOT_WIDTH = 20
SLOT_HEIGHT = 8
CHAMFER_SIZE = 0.8
BOSS_DIA = 15
BOSS_HEIGHT = BRACKET_THICKNESS
HOLE_DIA = 5
COUNTERBORE_DIA = 10
COUNTERBORE_DEPTH = 4
HOLE_SPACING = 40

body = s3d.loft("Bracket",
    s3d.at(s3d.rect(BOTTOM_WIDTH, BOTTOM_HEIGHT), z=0),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=BRACKET_THICKNESS))
slot = s3d.loft("Slot cutter",
    s3d.at(s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), z=-BRACKET_THICKNESS),
    s3d.at(s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), z=0),
    s3d.at(s3d.slot(SLOT_WIDTH * 0.8, SLOT_HEIGHT * 0.8), z=BRACKET_THICKNESS),
    s3d.at(s3d.slot(SLOT_WIDTH * 0.8, SLOT_HEIGHT * 0.8), z=BRACKET_THICKNESS * 2))
s3d.cut(body, slot)
boss = s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING), cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.chamfer(body, CHAMFER_SIZE, angle=1)