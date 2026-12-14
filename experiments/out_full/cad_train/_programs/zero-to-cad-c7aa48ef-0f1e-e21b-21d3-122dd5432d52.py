import sand3d as s3d
import math

OUTER_RADIUS = 30
WALL_THICKNESS = 3
HEIGHT = 50
HONEY_CELL_DIA = 10
VENT_WIDTH = 8
VENT_HEIGHT = 20
VENT_OFFSET_Z = 15
CHAMFER = 1

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
shell = s3d.tube("XMountSocket", OUTER_RADIUS * 2, INNER_RADIUS * 2, HEIGHT)
vent = s3d.at(s3d.box("vent cutter", VENT_WIDTH, WALL_THICKNESS * 2, VENT_HEIGHT), x=OUTER_RADIUS - WALL_THICKNESS, y=0, z=HEIGHT / 2 + VENT_OFFSET_Z)
shell = s3d.cut(shell, vent)
s3d.chamfer(shell, CHAMFER, edges="cut", angle=45)