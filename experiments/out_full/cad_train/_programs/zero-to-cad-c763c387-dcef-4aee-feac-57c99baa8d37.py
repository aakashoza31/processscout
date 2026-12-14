import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 4.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 8.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 8.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_MARGIN = 10.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_DEPTH = 2.0
RIB_SPACING = 20.0
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("bracket base", s3d.poly([(-BRACKET_LENGTH / 2, -BRACKET_WIDTH / 2), (BRACKET_LENGTH / 2, -BRACKET_WIDTH / 2), (BRACKET_LENGTH / 2, BRACKET_WIDTH / 2 - NOTCH_DEPTH), (BRACKET_LENGTH / 2 - NOTCH_WIDTH, BRACKET_WIDTH / 2 - NOTCH_DEPTH), (BRACKET_LENGTH / 2 - NOTCH_WIDTH, BRACKET_WIDTH / 2), (-BRACKET_LENGTH / 2, BRACKET_WIDTH / 2)]), BRACKET_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BRACKET_THICKNESS)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
s3d.join(base, boss)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, BRACKET_THICKNESS + BOSS_HEIGHT)))
mounting_offset = BRACKET_WIDTH / 2 - MOUNTING_HOLE_MARGIN
mounting_length = BRACKET_LENGTH + BRACKET_THICKNESS + BOSS_HEIGHT
mounting_tool = s3d.at(s3d.cylinder("mounting hole tool", MOUNTING_HOLE_DIAMETER, mounting_length), x=0, y=mounting_offset, z=BRACKET_THICKNESS / 2, ry=90)
s3d.cut(base, mounting_tool, s3d.at(s3d.copy(mounting_tool), y=-mounting_offset))
rib_count = int((BRACKET_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
rib_tools = s3d.at(s3d.box("rib recess tool", RIB_WIDTH, RIB_THICKNESS, RIB_DEPTH), on=s3d.grid(rib_count, 1, RIB_SPACING), z=BRACKET_THICKNESS - RIB_DEPTH)
s3d.cut(base, rib_tools)