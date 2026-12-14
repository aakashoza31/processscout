import sand3d as s3d

HEX_SIDE = 30.0
HEX_RADIUS = HEX_SIDE
PLATE_THICKNESS = 8.0
TRIANGLE_SIDE = 20.0
CHAMFER_DISTANCE = 2.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
CYL_BOSS_DIAMETER = 12.0
CYL_BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 5.0
HOLE_PITCH = 30.0

base = s3d.extrude("BasePlate", s3d.polygon(6, HEX_RADIUS), PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_PITCH))
triangle = s3d.extrude("TriangleCutter", s3d.polygon(3, TRIANGLE_SIDE), PLATE_THICKNESS + 1)
s3d.cut(base, s3d.at(triangle, z=-0.001))
slot = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 1)
s3d.cut(base, s3d.at(slot, z=-0.001))
boss = s3d.at(s3d.cylinder("Boss", CYL_BOSS_DIAMETER, CYL_BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=[(0, 0)])