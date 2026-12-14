import sand3d as s3d
import math
FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 8.0
WALL_THICKNESS = 5.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 12.0
SET_SCREW_DIA = 4.0
COUNTERSINK_DIA = 10.0
COUNTERSINK_ANGLE = 82.0
MOUNT_HOLE_DIA = 6.0
MOUNT_SPACING_X = 40.0
MOUNT_SPACING_Y = 30.0
CHAMFER_SIZE = 1.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
inner_w = FRAME_WIDTH - 2 * WALL_THICKNESS
inner_h = FRAME_HEIGHT - 2 * WALL_THICKNESS
base = s3d.extrude('frame', s3d.rect(FRAME_WIDTH, FRAME_HEIGHT), FRAME_THICKNESS)
opening = s3d.at(s3d.extrude('opening', s3d.rect(inner_w, inner_h), FRAME_THICKNESS + 2), z=-1)
base = s3d.cut(base, opening)
boss = s3d.cylinder('boss', BOSS_DIA, BOSS_HEIGHT)
base = s3d.join(base, boss)
vribs = s3d.at(s3d.box('vertical rib', RIB_THICKNESS, inner_h, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), x=-5, z=2)
hribs = s3d.at(s3d.box('horizontal rib', inner_w, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 3, 0, RIB_SPACING), y=-5, z=2)
base = s3d.join(base, vribs, hribs)
s3d.hole(base, SET_SCREW_DIA, depth=BOSS_HEIGHT + FRAME_THICKNESS)
s3d.hole(base, SET_SCREW_DIA, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=s3d.Frame((0,0,0), normal=(0,0,-1)))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
slot = s3d.at(s3d.extrude('cable slot', s3d.slot(SLOT_LENGTH, SLOT_WIDTH), FRAME_THICKNESS + 2), y=FRAME_HEIGHT / 2 - WALL_THICKNESS / 2, z=-1)
base = s3d.cut(base, slot)
base = s3d.chamfer(base, CHAMFER_SIZE, angle=30)
