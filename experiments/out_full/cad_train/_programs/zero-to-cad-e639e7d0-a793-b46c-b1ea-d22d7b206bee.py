import sand3d as s3d
HOLE_RADIUS = 5
SPACER_THICKNESS = 8
FLANGE_OUTER_RADIUS = 45
FLANGE_INNER_RADIUS = HOLE_RADIUS + 5
BOSS_RADIUS = 15
BOSS_HEIGHT = 20
BOSS_CHAMFER = 1.0
SET_SCREW_SLOT_WIDTH = 5
SET_SCREW_SLOT_HEIGHT = 8
SET_SCREW_SLOT_DEPTH = SPACER_THICKNESS
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_RADIUS = (FLANGE_OUTER_RADIUS + FLANGE_INNER_RADIUS) / 2
POCKET_DEPTH = 5
POCKET_RADIUS = BOSS_RADIUS * 0.6

flange = s3d.extrude("flange", s3d.circle(FLANGE_OUTER_RADIUS * 2), SPACER_THICKNESS)
s3d.hole(flange, FLANGE_INNER_RADIUS * 2)
boss_lower_height = BOSS_HEIGHT - BOSS_CHAMFER
boss_lower = s3d.at(s3d.cylinder("boss_lower", BOSS_RADIUS * 2, boss_lower_height), z=SPACER_THICKNESS)
boss_top = s3d.at(s3d.cone("boss_chamfer", BOSS_RADIUS * 2, BOSS_CHAMFER, d2=2 * (BOSS_RADIUS - BOSS_CHAMFER)), z=SPACER_THICKNESS + boss_lower_height)
s3d.join(flange, boss_lower, boss_top)
s3d.pocket(flange, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=flange.face("top"))
s3d.hole(flange, MOUNT_HOLE_DIAMETER, depth=SPACER_THICKNESS, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
slot = s3d.at(s3d.box("set_screw_slot", SET_SCREW_SLOT_DEPTH, SET_SCREW_SLOT_HEIGHT, SET_SCREW_SLOT_WIDTH), x=FLANGE_OUTER_RADIUS, y=0, z=0)
s3d.cut(flange, slot)