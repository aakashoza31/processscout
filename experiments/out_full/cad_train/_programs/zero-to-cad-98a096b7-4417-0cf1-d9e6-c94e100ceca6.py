import sand3d as s3d
OUTER_DIAMETER = 60
WALL_THICKNESS = 4
SHELL_HEIGHT = 30
BOSS_DIAMETER = 30
BOSS_HEIGHT = 10
STEM_RADIUS = 4
STEM_HEIGHT = 20
FILLET_RADIUS = 2
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 6
SLOT_HEIGHT = 12

shell = s3d.cylinder("shell", OUTER_DIAMETER, SHELL_HEIGHT)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, SHELL_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(shell, cavity)
top_opening = s3d.box("top opening cutter", OUTER_DIAMETER * 0.6, 2 * WALL_THICKNESS, 2 * WALL_THICKNESS)
top_opening = s3d.at(top_opening, z=SHELL_HEIGHT - WALL_THICKNESS)
s3d.cut(shell, top_opening)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=SHELL_HEIGHT)
s3d.join(shell, boss)
stem = s3d.cylinder("stem", 2 * STEM_RADIUS, STEM_HEIGHT)
stem = s3d.at(stem, z=SHELL_HEIGHT + BOSS_HEIGHT)
s3d.chamfer(stem, CHAMFER_SIZE, edges="top", angle=30)
s3d.join(shell, stem)
slot = s3d.box("slot", WALL_THICKNESS + 0.2, SLOT_HEIGHT, SLOT_WIDTH)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 - (WALL_THICKNESS + 0.2) / 2, y=SHELL_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(shell, slot)