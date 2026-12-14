import sand3d as s3d
import math

CORNER_LEG = 80.0
THICKNESS = 10.0
SHELL_THICKNESS = 2.0
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_DISTANCE = SHELL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
CENTRAL_BOSS_DIA = 20.0
BOSS_HEIGHT = 6.0
HOLE_DIA = 8.0
HOLE_SPACING = 30.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 20.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 15.0
INNER_DEPTH = THICKNESS - 2 * SHELL_THICKNESS
INNER_INSET = SHELL_THICKNESS * math.sqrt(2)
TOP_CENTER = CORNER_LEG / 3

result = s3d.extrude("Triangular shell", s3d.poly([(0, 0), (CORNER_LEG, 0), (0, CORNER_LEG)]), THICKNESS)
cavity_profile = s3d.poly([(SHELL_THICKNESS, SHELL_THICKNESS), (CORNER_LEG - SHELL_THICKNESS - INNER_INSET, SHELL_THICKNESS), (SHELL_THICKNESS, CORNER_LEG - SHELL_THICKNESS - INNER_INSET)])
cavity = s3d.at(s3d.extrude("Shell cavity", cavity_profile, INNER_DEPTH), z=SHELL_THICKNESS)
s3d.cut(result, cavity)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="side", angle=45)
rib_depth = INNER_DEPTH + SHELL_THICKNESS
rib_cutter = s3d.at(s3d.box("Side rectangular cut", RIB_WIDTH, rib_depth, RIB_HEIGHT), x=CORNER_LEG / 2 + RIB_OFFSET, y=rib_depth / 2, z=THICKNESS / 2)
s3d.cut(result, rib_cutter)
boss = s3d.at(s3d.cylinder("Central boss", CENTRAL_BOSS_DIA, BOSS_HEIGHT), x=TOP_CENTER, y=TOP_CENTER, z=THICKNESS)
s3d.join(result, boss)
hole_frames = [s3d.Frame((TOP_CENTER - HOLE_SPACING / 2, TOP_CENTER, THICKNESS + BOSS_HEIGHT)), s3d.Frame((TOP_CENTER + HOLE_SPACING / 2, TOP_CENTER, THICKNESS + BOSS_HEIGHT))]
s3d.hole(result, HOLE_DIA, on=hole_frames)
slot_depth = INNER_DEPTH + SHELL_THICKNESS
slot_cutter = s3d.at(s3d.box("Side slot cutter", slot_depth, SLOT_WIDTH, SLOT_HEIGHT), x=slot_depth / 2, y=CORNER_LEG / 3, z=THICKNESS / 2)
s3d.cut(result, slot_cutter)