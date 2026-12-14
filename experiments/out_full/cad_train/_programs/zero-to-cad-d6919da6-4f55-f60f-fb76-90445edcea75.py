import sand3d as s3d
BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 4.0
BASE_CORNER_RADIUS = 3.0
GUSSET_HEIGHT = 15.0
GUSSET_THICKNESS = 5.0
CLIP_ARM_LENGTH = 30.0
CLIP_ARM_WIDTH = 12.0
CLIP_ARM_THICKNESS = 3.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 8.0
BOSS_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 1.0
base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
front_plane = s3d.Frame((0, BASE_DEPTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
back_plane = s3d.Frame((0, -BASE_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
front_gusset = s3d.extrude("Front gusset", s3d.poly([(0, BASE_THICKNESS / 2), (GUSSET_THICKNESS, BASE_THICKNESS / 2), (0, BASE_THICKNESS / 2 + GUSSET_HEIGHT)]), BASE_THICKNESS, on=front_plane)
back_gusset = s3d.extrude("Back gusset", s3d.poly([(0, BASE_THICKNESS / 2), (-GUSSET_THICKNESS, BASE_THICKNESS / 2), (0, BASE_THICKNESS / 2 + GUSSET_HEIGHT)]), BASE_THICKNESS, on=back_plane)
arm = s3d.box("Clip arm", CLIP_ARM_WIDTH, CLIP_ARM_THICKNESS, CLIP_ARM_LENGTH)
arm = s3d.at(arm, y=BASE_DEPTH / 2 - CLIP_ARM_THICKNESS / 2, z=BASE_THICKNESS)
s3d.chamfer(arm, CHAMFER_SIZE, edges="side", angle=30)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS)
part = s3d.merge(base, front_gusset, back_gusset, arm, boss)
s3d.hole(part, BOSS_HOLE_DIAMETER, depth=BASE_THICKNESS + BOSS_HEIGHT)