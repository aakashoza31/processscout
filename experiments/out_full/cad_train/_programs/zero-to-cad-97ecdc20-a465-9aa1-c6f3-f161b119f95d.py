import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 25.0
BOSS_BASE_RADIUS = 15.0
BOSS_HEIGHT = 10.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 8.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0
NUM_RIBS = int(BLOCK_LENGTH / RIB_SPACING) - 1

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.extrude("Triangular Boss", s3d.polygon(3, BOSS_BASE_RADIUS * 2), BOSS_HEIGHT), y=BLOCK_WIDTH / 2 - BOSS_BASE_RADIUS, z=BLOCK_HEIGHT, rz=90)
s3d.fillet(boss, FILLET_RADIUS / 2, edges="top")
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_OFFSET_X, 0), (HOLE_OFFSET_X, 0)])
pocket_tool = s3d.at(s3d.extrude("Pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH + 1), z=-1)
s3d.cut(base, pocket_tool)
rib_tool = s3d.extrude("Rib pocket tool", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_HEIGHT + 1)
ribs = s3d.at(rib_tool, on=s3d.grid(NUM_RIBS, 1, RIB_SPACING).move(y=-BLOCK_WIDTH / 4), z=BLOCK_HEIGHT-RIB_HEIGHT)
s3d.cut(base, ribs)
s3d.chamfer(base, FILLET_RADIUS / 2, edges="top")