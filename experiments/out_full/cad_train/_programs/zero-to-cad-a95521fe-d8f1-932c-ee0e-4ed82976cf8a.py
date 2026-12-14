import sand3d as s3d
OUTER_DIAMETER = 80.0
SHELL_THICKNESS = 5.0
SHELL_HEIGHT = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
SCREW_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 3.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_COUNT = 4
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - SHELL_THICKNESS
boss_radius = BOSS_DIAMETER / 2
shell = s3d.cylinder("Base shell", OUTER_DIAMETER, SHELL_HEIGHT)
s3d.hole(shell, inner_radius * 2, depth=SHELL_HEIGHT - SHELL_THICKNESS)
s3d.chamfer(shell, CHAMFER_SIZE, edges="top", angle=30)
boss_x = inner_radius - boss_radius / 2
boss_bottom = SHELL_HEIGHT / 2 - BOSS_HEIGHT / 2
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, z=boss_bottom)
s3d.hole(boss, SCREW_DIAMETER, on=(boss_x, 0), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.join(shell, boss)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, inner_radius), z=SHELL_HEIGHT/2-RIB_HEIGHT/2)
s3d.join(shell, ribs)