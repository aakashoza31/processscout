import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
SHAFT_DIAMETER = 10.0
TOOTH_HEIGHT = 4.0
GROOVE_WIDTH = 6.0
GROOVE_SPACING = 5.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("Part", OUTER_DIAMETER, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
part = s3d.join(base, boss)
s3d.hole(part, SHAFT_DIAMETER)
outer_radius = OUTER_DIAMETER / 2
outer_rad_center = outer_radius - TOOTH_HEIGHT / 2
inner_rad_center = outer_radius - TOOTH_HEIGHT - GROOVE_SPACING - TOOTH_HEIGHT / 2
groove_depth = GROOVE_WIDTH * 1.5
outer_cuts = s3d.at(s3d.box("Outer groove", TOOTH_HEIGHT, groove_depth, BASE_THICKNESS + BOSS_HEIGHT), y=-groove_depth / 2, on=s3d.ring(4, outer_rad_center))
inner_cuts = s3d.at(s3d.box("Inner groove", TOOTH_HEIGHT, groove_depth, BASE_THICKNESS + BOSS_HEIGHT), y=-groove_depth / 2, on=s3d.ring(4, inner_rad_center))
s3d.cut(part, outer_cuts, inner_cuts)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="cut", angle=30)
