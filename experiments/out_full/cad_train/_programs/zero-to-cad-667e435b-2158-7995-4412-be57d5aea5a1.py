import sand3d as s3d

OVERALL_SIZE = 80.0
THICKNESS = 10.0
BEARING_DIA = 30.0
BOSS_SIZE = 15.0
BOSS_HEIGHT = 8.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
EDGE_CHAMFER = 1.0

offset = OVERALL_SIZE / 2 - BOSS_SIZE / 2
base = s3d.extrude("Retainer", s3d.rect(OVERALL_SIZE, OVERALL_SIZE, chamfer=EDGE_CHAMFER), THICKNESS)
boss = s3d.extrude("Boss", s3d.rect(BOSS_SIZE, BOSS_SIZE, chamfer=EDGE_CHAMFER), BOSS_HEIGHT)
bosses = s3d.at(boss, on=[s3d.Frame((-offset, -offset, 0)), s3d.Frame((offset, -offset, 0)), s3d.Frame((offset, offset, 0)), s3d.Frame((-offset, offset, 0))], z=THICKNESS / 2)
s3d.join(base, bosses)
s3d.hole(base, BEARING_DIA)
