import sand3d as s3d

CAP_DIAMETER = 70
CAP_HEIGHT = 20
WALL_THICKNESS = 2
BLIND_HOLE_DIAMETER = 10
BLIND_HOLE_DEPTH = 15
CABLE_SLOT_WIDTH = 5
CABLE_SLOT_DEPTH = 2
BOSS_DIAMETER = 8
BOSS_HEIGHT = 4
BOSS_SPACING = 20
CHAMFER_SIZE = 0.5

cap = s3d.cylinder("Cap", CAP_DIAMETER, CAP_HEIGHT)
cavity = s3d.cylinder("Interior cavity", CAP_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.hole(cap, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=cap.face("top"))
slot = s3d.box("Cable slot", CABLE_SLOT_WIDTH, CAP_HEIGHT * 0.6, CABLE_SLOT_DEPTH + WALL_THICKNESS)
slot = s3d.at(slot, x=CAP_DIAMETER / 2 - WALL_THICKNESS / 2, z=CABLE_SLOT_DEPTH / 2)
s3d.cut(cap, slot)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=WALL_THICKNESS - 0.01)
bosses = s3d.at(boss, on=s3d.grid(2, 2, BOSS_SPACING, BOSS_SPACING))
s3d.join(cap, bosses)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")