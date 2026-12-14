import sand3d as s3d

PLATE_SIDE = 80.0
PLATE_THICKNESS = 10.0
POCKET_SIDE = 50.0
POCKET_DEPTH = 6.0
WALL_THICKNESS = 2.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 8.0
SET_SCREW_OFFSET = 20.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.5
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0

base = s3d.extrude("Part", s3d.rect(PLATE_SIDE, PLATE_SIDE), PLATE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=[(-SET_SCREW_OFFSET, 0, PLATE_THICKNESS + BOSS_HEIGHT), (SET_SCREW_OFFSET, 0, PLATE_THICKNESS + BOSS_HEIGHT)])
groove = s3d.at(s3d.extrude("groove cutter", s3d.rect(POCKET_SIDE, POCKET_SIDE), POCKET_DEPTH + 2), z=PLATE_THICKNESS - POCKET_DEPTH - 1)
inner = s3d.at(s3d.extrude("groove core", s3d.rect(POCKET_SIDE - 2 * WALL_THICKNESS, POCKET_SIDE - 2 * WALL_THICKNESS), POCKET_DEPTH + 4), z=PLATE_THICKNESS - POCKET_DEPTH - 2)
s3d.cut(groove, inner)
s3d.cut(base, groove)
s3d.chamfer(base, CHAMFER_SIZE)
