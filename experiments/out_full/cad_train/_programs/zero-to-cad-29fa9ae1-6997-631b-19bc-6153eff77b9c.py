import sand3d as s3d

HEX_FLAT_TO_FLAT = 70.0
HEX_HEIGHT = 10.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
SLOT_LENGTH = 65.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 20.0
HOLE_RADIUS = 2.5
CBORE_DIAMETER = 8.5
CBORE_DEPTH = 3.0
HOLE_RADIUS_DISTANCE = 18.0
CHAMFER_DISTANCE = 1.0

base_radius = HEX_FLAT_TO_FLAT / 1.73
base = s3d.extrude("Part", s3d.polygon(6, 2 * base_radius), HEX_HEIGHT)
base = s3d.at(base, rz=30)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HEX_HEIGHT)
s3d.join(base, boss)
slot_tool = s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, 25)
s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(1, 2, 0, SLOT_SPACING).move(y=SLOT_SPACING / 2)))
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.ring(6, HOLE_RADIUS_DISTANCE), cbore=(CBORE_DIAMETER, CBORE_DEPTH))