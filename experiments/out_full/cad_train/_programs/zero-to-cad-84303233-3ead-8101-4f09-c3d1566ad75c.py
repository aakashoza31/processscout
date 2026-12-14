import sand3d as s3d

OUTER_SQUARE_SIZE = 80.0
TUBE_LENGTH = 60.0
WALL_THICKNESS = 2.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 3.5
CHAMFER_SIZE = 1.0
HOLE_SPACING = 15.0

tube = s3d.extrude("Tube", s3d.rect(OUTER_SQUARE_SIZE, OUTER_SQUARE_SIZE, chamfer=CHAMFER_SIZE), TUBE_LENGTH)
cavity = s3d.extrude("Cavity", s3d.rect(OUTER_SQUARE_SIZE - 2 * WALL_THICKNESS, OUTER_SQUARE_SIZE - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), TUBE_LENGTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(tube, cavity)
boss = s3d.extrude("Boss", s3d.rect(BOSS_SIZE, BOSS_SIZE), BOSS_HEIGHT)
boss = s3d.at(boss, z=TUBE_LENGTH)
s3d.join(tube, boss)
hole_frames = s3d.grid(1, 5, 0, HOLE_SPACING).move(z=TUBE_LENGTH / 2).turn(ry=90)
s3d.hole(tube, HOLE_DIAMETER, depth=OUTER_SQUARE_SIZE + WALL_THICKNESS + HOLE_DIAMETER, on=hole_frames)