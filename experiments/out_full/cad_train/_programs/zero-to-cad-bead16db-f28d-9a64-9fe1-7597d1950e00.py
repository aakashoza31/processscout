import sand3d as s3d
import math

PIPE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 15.0
POCKET_LENGTH = 30.0
POCKET_THICKNESS = WALL_THICKNESS + 0.5
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 8.0
CHAMFER_DISTANCE = 2.0

pipe = s3d.cylinder("Pipe", 2 * OUTER_RADIUS, PIPE_LENGTH)
inner_radius = OUTER_RADIUS - WALL_THICKNESS
inner_length = PIPE_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Cavity", 2 * inner_radius, inner_length), z=WALL_THICKNESS)
s3d.cut(pipe, cavity)
pocket_cutter_depth = POCKET_THICKNESS + WALL_THICKNESS
pocket_cutter_center_x = OUTER_RADIUS - POCKET_THICKNESS / 2
pocket = s3d.at(s3d.box("Pocket", pocket_cutter_depth, POCKET_WIDTH, POCKET_LENGTH), x=pocket_cutter_center_x, z=-POCKET_LENGTH / 2)
s3d.cut(pipe, pocket)
boss_overlap = WALL_THICKNESS
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT + boss_overlap), z=PIPE_LENGTH - boss_overlap)
s3d.join(pipe, boss)
s3d.chamfer(pipe, CHAMFER_DISTANCE, angle=45)
