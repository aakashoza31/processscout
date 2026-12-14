import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 20.0
BOSS_HEIGHT = 15.0
BOSS_RADIUS = 10.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FACTOR = 0.7
WALL_THICKNESS = 5.0
RIB_HEIGHT = CAP_THICKNESS

cap = s3d.extrude("Cap", s3d.polygon(8, CAP_DIAMETER), CAP_THICKNESS)
s3d.chamfer(cap, CHAMFER_SIZE, edges="side")
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=CAP_THICKNESS)
s3d.join(cap, boss)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(8, CAP_DIAMETER / 2 * HOLE_OFFSET_FACTOR))