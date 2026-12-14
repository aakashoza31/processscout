import sand3d as s3d
KNOB_DIAMETER = 70
WALL_THICKNESS = 1.2
HEIGHT = 30
REINFORCED_EDGE_HEIGHT = 5
REINFORCED_EDGE_THICKNESS = 2.5
CENTER_HOLE_DIAMETER = 10
BOSS_WIDTH = 12
BOSS_DEPTH = 6
BOSS_HEIGHT = 8
CHAMFER_SIZE = 0.2

inner_radius = (KNOB_DIAMETER - 2 * WALL_THICKNESS) / 2
outer_radius = KNOB_DIAMETER / 2
reinforced_radius = outer_radius + REINFORCED_EDGE_THICKNESS

body = s3d.revolve("Knob", [(inner_radius, 0), (inner_radius, HEIGHT - REINFORCED_EDGE_HEIGHT), (outer_radius, HEIGHT - REINFORCED_EDGE_HEIGHT), (reinforced_radius, HEIGHT), (reinforced_radius, 0)])
s3d.chamfer(body, CHAMFER_SIZE)
boss_center_x = inner_radius - BOSS_DEPTH / 2
boss = s3d.at(s3d.box("Interior boss", BOSS_DEPTH, BOSS_WIDTH, BOSS_HEIGHT), x=boss_center_x)
s3d.join(body, boss)