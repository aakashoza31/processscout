import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 10.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 7.0
CHAMFER_SIZE = 0.5
HOLE_SPACING = 30.0

base = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")

rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = [
    s3d.at(s3d.copy(rib), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=(PLATE_THICKNESS + RIB_THICKNESS) / 2),
    s3d.at(s3d.copy(rib), x=-PLATE_WIDTH / 2 + RIB_WIDTH / 2, z=(PLATE_THICKNESS + RIB_THICKNESS) / 2),
    s3d.at(s3d.copy(rib), y=PLATE_HEIGHT / 2 - RIB_HEIGHT / 2, z=(PLATE_THICKNESS + RIB_THICKNESS) / 2),
    s3d.at(s3d.copy(rib), y=-PLATE_HEIGHT / 2 + RIB_HEIGHT / 2, z=(PLATE_THICKNESS + RIB_THICKNESS) / 2),
]
s3d.delete(rib)
s3d.join(base, ribs)

boss = s3d.at(s3d.cylinder("CentralBoss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH,
         on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(z=PLATE_THICKNESS + BOSS_HEIGHT - BLIND_HOLE_DEPTH))