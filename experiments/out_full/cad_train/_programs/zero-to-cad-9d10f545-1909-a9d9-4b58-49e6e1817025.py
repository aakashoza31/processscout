import sand3d as s3d
import math

OVERALL_DIAMETER = 80.0
OVERALL_THICKNESS = 15.0
INNER_DIAMETER = 30.0
GROOVE_RADIUS = 38.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
PIN_HOLE_DIAMETER = 8.0
PIN_HOLE_OFFSET = 20.0
BOSS_DIAMETER = 12.0
BOSS_OFFSET_ANGLE = 45.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_COUNT = 3
CHAMFER_DISTANCE = 0.5
BOSS_HEIGHT = 3.0

base = s3d.cylinder("base", OVERALL_DIAMETER, OVERALL_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.hole(base, PIN_HOLE_DIAMETER, on=(PIN_HOLE_OFFSET, 0))
groove_tool = s3d.at(s3d.cylinder("groove_tool", GROOVE_WIDTH, GROOVE_DEPTH), x=GROOVE_RADIUS, z=OVERALL_THICKNESS-GROOVE_DEPTH)
s3d.cut(base, groove_tool)
boss_radius = OVERALL_DIAMETER/2-BOSS_DIAMETER/2
boss_x = boss_radius*math.cos(math.radians(BOSS_OFFSET_ANGLE))
boss_y = boss_radius*math.sin(math.radians(BOSS_OFFSET_ANGLE))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, y=boss_y)
s3d.join(base, boss)
rib_radius = INNER_DIAMETER/2+(OVERALL_DIAMETER-INNER_DIAMETER)/4
slots = s3d.at(s3d.box("rib_slot", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius))
s3d.cut(base, slots)