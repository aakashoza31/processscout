import sand3d as s3d

FRAME_OUTER_WIDTH = 80.0
FRAME_OUTER_LENGTH = 60.0
WALL_THICKNESS = 5.0
PLATE_THICKNESS = 5.0
LIP_WIDTH = 3.0
LIP_HEIGHT = 2.0
LIP_FILLET = 0.5
CHAMFER_SIZE = 0.5
BOLT_DIA = 4.0
BOLT_HEAD_DIA = 7.0
BOLT_HEAD_DEPTH = 1.5
RIB_WIDTH = 10.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 3.0

MARGIN = WALL_THICKNESS + 2.0
TOTAL_DEPTH = PLATE_THICKNESS + LIP_HEIGHT
RIB_X = RIB_OFFSET + WALL_THICKNESS + RIB_WIDTH / 2
HOLE_Y = FRAME_OUTER_LENGTH / 2 - MARGIN
HOLE_X = FRAME_OUTER_WIDTH / 2 - MARGIN

plate = s3d.box("frame", FRAME_OUTER_WIDTH, FRAME_OUTER_LENGTH, PLATE_THICKNESS)
lip = s3d.extrude("lip", s3d.rect(FRAME_OUTER_WIDTH, FRAME_OUTER_LENGTH), LIP_HEIGHT)
lip = s3d.at(lip, z=PLATE_THICKNESS)
lip_opening = s3d.box("lip opening", FRAME_OUTER_WIDTH - 2 * LIP_WIDTH, FRAME_OUTER_LENGTH - 2 * LIP_WIDTH, 2 * LIP_HEIGHT)
lip_opening = s3d.at(lip_opening, z=PLATE_THICKNESS)
s3d.cut(lip, lip_opening)
s3d.join(plate, lip)

ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=RIB_X)
rib_other = s3d.at(s3d.copy(ribs), x=-RIB_X)
s3d.join(plate, ribs, rib_other)

boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS + LIP_HEIGHT)
s3d.join(plate, boss)

hole_frames = s3d.grid(1, 2, 0, 2 * HOLE_Y).move(y=0).join if False else [s3d.Frame((0, HOLE_Y, 0)), s3d.Frame((0, -HOLE_Y, 0)), s3d.Frame((HOLE_X, 0, 0)), s3d.Frame((-HOLE_X, 0, 0))]
s3d.hole(plate, BOLT_DIA, cbore=(BOLT_HEAD_DIA, BOLT_HEAD_DEPTH), on=hole_frames)

s3d.chamfer(plate, CHAMFER_SIZE, angle=20)
s3d.fillet(plate, LIP_FILLET, edges="all")