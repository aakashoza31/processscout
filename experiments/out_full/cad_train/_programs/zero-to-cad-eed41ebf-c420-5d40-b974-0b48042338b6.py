import sand3d as s3d
OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
SET_SCREW_DIAMETER = 6.0
SET_SCREW_OFFSET = BOSS_DIAMETER / 2 + 5.0
CHAMFER_DISTANCE = 1.0
FLANGE_HEIGHT = 5.0
FLANGE_OUTER_DIAMETER = 95.0
RIB_WIDTH = 6.0
RIB_RADIAL_WIDTH = WALL_THICKNESS + 1.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
boss_radius = BOSS_DIAMETER / 2
rib_length = (inner_radius - boss_radius) - 5.0
rib_radius = inner_radius + RIB_RADIAL_WIDTH / 2
body = s3d.extrude("body", s3d.circle(OUTER_DIAMETER), HEIGHT)
cavity = s3d.extrude("cavity", s3d.circle(inner_radius * 2), HEIGHT - BOSS_HEIGHT + CHAMFER_DISTANCE)
s3d.cut(body, cavity)
flange = s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_HEIGHT), z=HEIGHT)
s3d.join(body, flange)
s3d.chamfer(body, CHAMFER_DISTANCE)
rib = s3d.box("rib", RIB_RADIAL_WIDTH, rib_length, RIB_WIDTH)
ribs = s3d.at(rib, on=s3d.ring(4, rib_radius).move(z=0))
s3d.join(body, ribs)
s3d.hole(body, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET, 0))