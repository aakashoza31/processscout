import sand3d as s3d
import math
OUTER_FLAT = 40.0
HEIGHT = 20.0
THICKNESS = 3.0
CHAMFER = 0.5
HOLE_DIA = 5.0
SLOT_W = 6.0
SLOT_H = 4.0
SLOT_D = 10.0
MOUNT_HOLE_DIA = 3.0
MOUNT_SPACING = 12.0
BOSS_DIA = 8.0
BOSS_H = 4.0
CIRCUM_DIA = OUTER_FLAT / math.cos(math.radians(30))
INNER_FLAT = OUTER_FLAT - 2.0 * THICKNESS
INNER_CIRCUM_DIA = INNER_FLAT / math.cos(math.radians(30))
CUTTER_DEPTH = THICKNESS + SLOT_D
THROUGH_DEPTH = HEIGHT + 2.0 * THICKNESS
BOSS_OFFSET = MOUNT_SPACING
body = s3d.extrude("HexSpacerShell", s3d.polygon(6, CIRCUM_DIA), HEIGHT)
s3d.chamfer(body, CHAMFER, edges="side")
cavity = s3d.at(s3d.extrude("InternalCavity", s3d.polygon(6, INNER_CIRCUM_DIA), HEIGHT - 2.0 * THICKNESS), z=THICKNESS)
s3d.chamfer(cavity, CHAMFER, edges="side")
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIA)
slot = s3d.at(s3d.box("side_slot", SLOT_W, CUTTER_DEPTH, SLOT_H), y=OUTER_FLAT / 2.0 - SLOT_D / 2.0, z=HEIGHT / 2.0)
s3d.cut(body, slot)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_H), on=[s3d.Frame((0, 0, 0)), s3d.Frame((BOSS_OFFSET, 0, 0))], z=2.0)
s3d.join(body, bosses)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))