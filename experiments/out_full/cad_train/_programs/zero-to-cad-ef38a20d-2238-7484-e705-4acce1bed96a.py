import sand3d as s3d
import math

CHUTE_LENGTH = 100.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
INCLINE_ANGLE = 10.0
VENT_WIDTH = 8.0
VENT_HEIGHT = 12.0
VENT_SPACING = 20.0
MOUTH_FILLET = 1.5
EDGE_CHAMFER = 1.0

inner_width = CHUTE_WIDTH - 2 * WALL_THICKNESS
inner_height = CHUTE_HEIGHT - WALL_THICKNESS
vent_cut_depth = WALL_THICKNESS * 1.2

chute = s3d.box("Chute", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT)
cavity = s3d.at(s3d.box("Shell cavity", CHUTE_LENGTH - 2 * WALL_THICKNESS, inner_width, CHUTE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(chute, cavity)
wedge = s3d.at(s3d.box("Inclined cutter", CHUTE_LENGTH, inner_width, inner_height), z=WALL_THICKNESS, ry=INCLINE_ANGLE)
s3d.cut(chute, wedge)
vent_frames = [s3d.Frame((CHUTE_LENGTH / 2, 0, WALL_THICKNESS)), s3d.Frame((CHUTE_LENGTH / 2, 0, WALL_THICKNESS + VENT_SPACING))]
s3d.pocket(chute, s3d.rect(VENT_WIDTH, VENT_HEIGHT), depth=vent_cut_depth, on=vent_frames)