import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
HEX_OUTER_RADIUS = 30.0
HEX_INNER_RADIUS = 24.0
FRAME_HEIGHT = 10.0
FRAME_THICKNESS = 5.0
BOSS_HEIGHT = 6.0
BOSS_RADIUS = 8.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 4.0
FILLET_RADIUS = 2.0
SCREW_HOLE_DIAMETER = 5.0
SCREW_PATTERN_RADIUS = 20.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
platform = s3d.extrude("hex platform", s3d.polygon(6, HEX_OUTER_RADIUS * 2), FRAME_HEIGHT, on=base.face("top"))
s3d.fillet(platform, FILLET_RADIUS, edges="all")
s3d.join(base, platform)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS + FRAME_HEIGHT - BOSS_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=RIB_DEPTH / 2, z=BASE_THICKNESS)
s3d.join(base, boss, rib)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.ring(6, SCREW_PATTERN_RADIUS), depth=BASE_THICKNESS + FRAME_HEIGHT + BOSS_HEIGHT)
