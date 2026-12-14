import sand3d as s3d
OUTER_DIAMETER = 80.0
HEIGHT = 30.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLES_PER_ROW = 5
HOLE_ROWS = 2
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = HEIGHT / 2
RIB_THICKNESS = SHELL_THICKNESS
body = s3d.cylinder("Shell", OUTER_DIAMETER, HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")
cavity = s3d.at(s3d.cylinder("Interior cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=SHELL_THICKNESS)
s3d.join(body, boss)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, OUTER_DIAMETER / 2 - RIB_THICKNESS / 2))
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLES_PER_ROW, OUTER_DIAMETER / 2 - SHELL_THICKNESS - 2.0))
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLES_PER_ROW, OUTER_DIAMETER / 2 - SHELL_THICKNESS - 4.0))