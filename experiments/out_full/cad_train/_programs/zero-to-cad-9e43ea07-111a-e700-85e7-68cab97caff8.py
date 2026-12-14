import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
COVER_THICKNESS = 10.0
DRAFT_ANGLE = 2.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 3.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0
PIN_HOLE_DIAMETER = 4.0
PIN_HOLE_COUNT = 4
PIN_HOLE_RADIUS_OFFSET = BOSS_DIAMETER / 2 + 5.0
CHAMFER_SIZE = 0.5
RIB_COUNT = 6
RIB_WIDTH = 2.0
RIB_LENGTH = OUTER_DIAMETER / 2 - BOSS_DIAMETER / 2 - 5.0
RIB_HEIGHT = 2.0
VENT_WIDTH = 8.0
VENT_LENGTH = 20.0
VENT_DEPTH = 2.0
outer_radius = OUTER_DIAMETER / 2
top_radius = outer_radius - COVER_THICKNESS * math.tan(math.radians(DRAFT_ANGLE))
groove_inner_radius = outer_radius - GROOVE_WIDTH
rib_center_radius = BOSS_DIAMETER / 2 + RIB_LENGTH / 2
cover = s3d.extrude("cover", s3d.circle(OUTER_DIAMETER), COVER_THICKNESS, taper=DRAFT_ANGLE)
cover = s3d.at(cover, z=5.0)
s3d.chamfer(cover, CHAMFER_SIZE, edges="all", angle=30)
groove_outer = s3d.cylinder("groove cutter outer", top_radius * 2, GROOVE_DEPTH + 0.1)
groove_inner = s3d.cylinder("groove cutter inner", groove_inner_radius * 2, GROOVE_DEPTH + 0.1)
groove_tool = s3d.cut(groove_outer, groove_inner)
groove_tool = s3d.at(groove_tool, z=5.0 + COVER_THICKNESS - GROOVE_DEPTH - 0.05)
s3d.cut(cover, groove_tool)
boss = s3d.at(s3d.cylinder("underside boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(cover, boss)
s3d.hole(cover, PIN_HOLE_DIAMETER, depth=COVER_THICKNESS + BOSS_HEIGHT + 2.0, on=s3d.ring(PIN_HOLE_COUNT, PIN_HOLE_RADIUS_OFFSET).move(z=5.0))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
ribs = s3d.at(rib, z=5.0, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(cover, ribs)
vent = s3d.extrude("vent cutter", s3d.rect(VENT_WIDTH, VENT_LENGTH), VENT_DEPTH + 0.1)
vent = s3d.at(vent, z=5.0 + COVER_THICKNESS - VENT_DEPTH - 0.05)
s3d.cut(cover, vent)