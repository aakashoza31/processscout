import sand3d as s3d

STUB_WIDTH = 60.0
STUB_DEPTH = 30.0
STUB_HEIGHT = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
RIB_COUNT = 2
BASE_HEIGHT = STUB_HEIGHT + CHAMFER_DISTANCE
RIB_DEPTH = STUB_DEPTH - 2 * CHAMFER_DISTANCE
FIRST_OFFSET = -STUB_WIDTH / 2 + RIB_SPACING / 2
WORKPLANE_X = FIRST_OFFSET + FIRST_OFFSET + RIB_SPACING
X_SHIFT = -(WORKPLANE_X - BOSS_DIAMETER / 2 + STUB_WIDTH / 2) / 2

base = s3d.extrude("base", s3d.rect(STUB_WIDTH, STUB_DEPTH), BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(base, FILLET_RADIUS)
s3d.at(base, x=X_SHIFT)
first_x = FIRST_OFFSET + X_SHIFT
boss_x = WORKPLANE_X + X_SHIFT
cutter = s3d.extrude("rib recess cutter", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT + CHAMFER_DISTANCE)
cutter_z = STUB_HEIGHT - RIB_HEIGHT / 2 - (RIB_HEIGHT + CHAMFER_DISTANCE) / 2
s3d.cut(base, s3d.at(cutter, x=first_x, z=cutter_z), s3d.at(s3d.copy(cutter), x=boss_x, z=cutter_z))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, z=BASE_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=(boss_x, 0))