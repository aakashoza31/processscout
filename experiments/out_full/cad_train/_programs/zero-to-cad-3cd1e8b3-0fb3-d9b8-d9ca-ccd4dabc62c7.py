import sand3d as s3d

OUTER_TEETH = 20
INNER_TEETH = 10
MODULE = 5
GEAR_THICKNESS = 12
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
SHAFT_RADIUS = 6
CHAMFER_SIZE = 0.3
BOSS_WIDTH = 20
BOSS_HEIGHT = 8
BOSS_OFFSET = 30
OVERLAP = 1.0

outer_root = OUTER_TEETH * MODULE / 2 - 1.25 * MODULE
inner_root = INNER_TEETH * MODULE / 2 + 1.25 * MODULE
radial_depth = ADDENDUM + DEDENDUM
outer_width = 2 * 3.14 * MODULE / 2 * 0.6
inner_width = outer_width / 2
gear = s3d.cylinder("gear", 2 * outer_root, GEAR_THICKNESS)
tooth = s3d.box("tooth", outer_width, radial_depth, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(OUTER_TEETH, outer_root - OVERLAP + radial_depth / 2))
gear = s3d.join(gear, teeth)
cut_tool = s3d.box("internal tooth cut", inner_width, radial_depth, GEAR_THICKNESS * 2)
cuts = s3d.at(cut_tool, on=s3d.ring(INNER_TEETH, inner_root - OVERLAP - radial_depth / 2))
gear = s3d.cut(gear, cuts)
s3d.hole(gear, 2 * SHAFT_RADIUS)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_WIDTH, BOSS_HEIGHT), x=BOSS_OFFSET)
gear = s3d.join(gear, boss)
s3d.hole(gear, 3, depth=BOSS_HEIGHT, on=(BOSS_OFFSET, 0))