import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
BOSS_EXTENSION = 8.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 10.0
EDGE_CHAMFER = 1.0
PILOT_HOLE_DIAMETER = 5.0
PILOT_HOLE_RADIUS = 30.0
PILOT_HOLE_COUNT = 12

plate = s3d.extrude("BasePlate", s3d.poly([(-40, -40), (40, -40), (40, 40), (4, 40), (0, 48), (-4, 40), (-40, 40)], chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, PILOT_HOLE_DIAMETER, on=s3d.ring(PILOT_HOLE_COUNT, PILOT_HOLE_RADIUS))