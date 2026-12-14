import sand3d as s3d

WIDTH = 102.5
LENGTH = 361.2
HEIGHT = 105.4
HOUSING_DEPTH = 102.5
WALL = 5
BEAM_WIDTH = 28
BEAM_HEIGHT = 28

housing = s3d.box("housing", WIDTH, HOUSING_DEPTH, HEIGHT)
housing = s3d.at(housing, y=(LENGTH - HOUSING_DEPTH) / 2)
cavity = s3d.box("housing cavity", WIDTH - 2 * WALL, HOUSING_DEPTH - WALL, HEIGHT - 2 * WALL)
cavity = s3d.at(cavity, y=(LENGTH - HOUSING_DEPTH) / 2 - WALL / 2, z=WALL)
housing = s3d.cut(housing, cavity)
beam_length = LENGTH - WALL
beam = s3d.box("beam", BEAM_WIDTH, beam_length, BEAM_HEIGHT)
beam = s3d.at(beam, y=-LENGTH / 2 + beam_length / 2, z=(HEIGHT - BEAM_HEIGHT) / 2)
s3d.join(housing, beam)