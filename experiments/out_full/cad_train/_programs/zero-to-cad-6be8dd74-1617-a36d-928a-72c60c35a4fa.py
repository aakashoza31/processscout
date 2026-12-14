import sand3d as s3d
import math

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
PIN_HOLE_DIA = 5.0
EDGE_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
RIB_LENGTH = BRACKET_WIDTH - 2 * RIB_HEIGHT

bracket = s3d.extrude("bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS)
s3d.fillet(bracket, EDGE_FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(bracket, boss)
s3d.hole(bracket, PIN_HOLE_DIA, depth=BOSS_HEIGHT, on=(0, 0))
s3d.hole(bracket, MOUNT_HOLE_DIA, on=[(-BRACKET_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (BRACKET_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="top")
