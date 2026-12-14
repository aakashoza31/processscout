import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 12.0
BORE_DIAMETER = 20.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 3.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNTERBORE_DIA = 10.0
MOUNT_HOLE_COUNTERBORE_DEPTH = 4.0
MOUNT_HOLE_COUNT = 4
BORE_FILLET = 1.0
CENTER_BOSS_DIAMETER = 30.0
CENTER_BOSS_HEIGHT = 4.0

flange = s3d.cylinder("Flange", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.hole(flange, BORE_DIAMETER)
s3d.fillet(flange, BORE_FILLET)
groove = s3d.cylinder("groove", OUTER_DIAMETER, GROOVE_DEPTH)
inner_mask = s3d.cylinder("groove inner mask", OUTER_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH + 2)
groove = s3d.cut(groove, inner_mask)
groove = s3d.at(groove, z=FLANGE_THICKNESS - GROOVE_DEPTH)
s3d.cut(flange, groove)
boss = s3d.cylinder("center boss", CENTER_BOSS_DIAMETER, CENTER_BOSS_HEIGHT)
boss = s3d.at(boss, z=FLANGE_THICKNESS - CENTER_BOSS_HEIGHT)
s3d.join(flange, boss)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, OUTER_DIAMETER / 2 - 10))