import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 15.0
LINE_WIDTH = 0.5
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
FILLET_SIZE = 0.8
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0

base = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(6, 1, HOLE_CIRCLE_RADIUS))
rib = s3d.at(s3d.extrude("Internal rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, r=FILLET_SIZE), 1.5 * KNOB_HEIGHT), z=-KNOB_HEIGHT / 2)
s3d.join(base, rib)