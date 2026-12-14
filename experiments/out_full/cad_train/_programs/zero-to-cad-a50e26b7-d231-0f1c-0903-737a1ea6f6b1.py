import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 40.0
FRAME_THICKNESS = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 6.0
MARGIN = 6.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
POCKET_DEPTH = 2.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0
RIB_OVERLAP = 1.0

def rib():
    return s3d.box("rib", RIB_WIDTH, RIB_HEIGHT + RIB_OVERLAP, FRAME_THICKNESS)

base = s3d.at(s3d.box("base", FRAME_LENGTH, FRAME_WIDTH, FRAME_THICKNESS), z=3, y=-4)
s3d.chamfer(base, CHAMFER_SIZE, edges="top bottom")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, FRAME_LENGTH - 2 * MARGIN, FRAME_WIDTH - 2 * MARGIN).move(y=-4))
pocket_tool = s3d.at(s3d.extrude("pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), 3 * FRAME_THICKNESS), z=1, y=-4)
s3d.cut(base, pocket_tool)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=9, y=-4)
s3d.join(base, boss)
ribs = s3d.at(rib(), on=s3d.grid(7, 1, RIB_WIDTH + RIB_SPACING).move(x=-8, y=19.5, z=0))
s3d.join(base, ribs)