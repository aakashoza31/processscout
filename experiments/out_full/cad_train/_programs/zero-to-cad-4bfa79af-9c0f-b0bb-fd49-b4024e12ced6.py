import sand3d as s3d

LINK_LENGTH = 80
LINK_WIDTH = 20
LINK_THICKNESS = 8
SLOT_WIDTH = 6
SLOT_DEPTH = 4
CHAMFER_DIST = 1
HOLE_DIA = 5
BOSS_DIA = 12
BOSS_LENGTH = 20
RIB_WIDTH = 5
RIB_HEIGHT = 3
RIB_SPACING = 15

base = s3d.box("base", LINK_LENGTH, LINK_WIDTH, LINK_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST)
boss_x = -LINK_LENGTH / 2 + BOSS_LENGTH / 2
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, LINK_THICKNESS), x=boss_x)
s3d.chamfer(boss, CHAMFER_DIST, angle=30)
base = s3d.join(base, boss)
rib_frames = s3d.grid(4, 1, RIB_SPACING).move(x=-RIB_SPACING / 6)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, LINK_WIDTH - 2 * CHAMFER_DIST, RIB_HEIGHT), on=rib_frames, z=LINK_THICKNESS - CHAMFER_DIST / 1000)
base = s3d.join(base, ribs)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, LINK_THICKNESS + 2), z=LINK_THICKNESS / 2 + (LINK_THICKNESS + 2) / 2)
s3d.chamfer(slot, CHAMFER_DIST)
base = s3d.cut(base, slot)
s3d.hole(base, HOLE_DIA, depth=LINK_THICKNESS + 2, on=s3d.Frame((0, 0, LINK_THICKNESS / 2)))