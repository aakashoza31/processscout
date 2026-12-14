import sand3d as s3d

LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 4.0
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
VENT_WIDTH = 30.0
VENT_HEIGHT = 10.0
VENT_DEPTH = 6.0
STIFFENER_THICKNESS = 3.0
STIFFENER_HEIGHT = OUTER_HEIGHT
STIFFENER_COUNT = 2
STIFFENER_SPACING = (OUTER_WIDTH - 2 * WALL_THICKNESS - STIFFENER_COUNT * STIFFENER_THICKNESS) / (STIFFENER_COUNT + 1)
CHAMFER_SIZE = 1.5
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 6.0
BORE_DIAMETER = 5.0
BORE_OFFSET_FROM_END = 10.0

housing = s3d.at(s3d.extrude("Housing", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH), x=-1.5, y=-4.0)
cavity = s3d.at(s3d.extrude("Cavity tool", s3d.rect(INNER_WIDTH, INNER_HEIGHT), LENGTH + 2 * WALL_THICKNESS), x=-1.5, y=-4.0, z=-WALL_THICKNESS)
s3d.cut(housing, cavity)
vent = s3d.at(s3d.extrude("Vent tool", s3d.rect(VENT_DEPTH + WALL_THICKNESS, VENT_HEIGHT), LENGTH + 2 * WALL_THICKNESS), x=OUTER_WIDTH / 2 - VENT_DEPTH / 2 + WALL_THICKNESS / 2 - 1.5, y=-4.0, z=-WALL_THICKNESS)
s3d.cut(housing, vent)
rib_frames = s3d.grid(1, STIFFENER_COUNT, 0, STIFFENER_SPACING).move(y=4.0)
rib = s3d.extrude("Stiffener", s3d.rect(STIFFENER_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), LENGTH)
ribs = s3d.at(rib, on=rib_frames, x=OUTER_WIDTH / 2 + STIFFENER_THICKNESS / 2 - 1.5, y=-4.0)
s3d.join(housing, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-1.5, y=-4.0, z=LENGTH / 2 - BOSS_HEIGHT / 2)
s3d.join(housing, boss)
s3d.hole(housing, BORE_DIAMETER, depth=LENGTH - BORE_OFFSET_FROM_END, on=s3d.Frame((-1.5, -4.0, LENGTH)))
s3d.chamfer(housing, CHAMFER_SIZE, edges="side", angle=1.0)