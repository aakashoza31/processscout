import sand3d as s3d

PAD_LENGTH = 80.0
PAD_WIDTH = 60.0
PAD_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 2.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_MARGIN = 12.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 4.0
RIB_THICKNESS = 6.0
RIB_SPACING = 20.0
POCKET_WIDTH = 14.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0

pad = s3d.box("pad", PAD_WIDTH, PAD_LENGTH, PAD_THICKNESS)
s3d.chamfer(pad, CHAMFER_SIZE, edges="top bottom")
s3d.hole(pad, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, PAD_WIDTH - 2 * MOUNTING_HOLE_MARGIN, PAD_LENGTH - 2 * MOUNTING_HOLE_MARGIN))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PAD_THICKNESS)
s3d.join(pad, boss)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), z=PAD_THICKNESS + BOSS_HEIGHT - POCKET_DEPTH)
s3d.cut(pad, pocket)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, PAD_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(1, 2, 0, PAD_LENGTH - RIB_SPACING))
rib_side = s3d.box("side rib", RIB_HEIGHT, RIB_THICKNESS, PAD_THICKNESS)
ribs_side = s3d.at(rib_side, on=s3d.grid(2, 1, PAD_WIDTH - RIB_SPACING, 0))
s3d.join(pad, ribs, ribs_side)