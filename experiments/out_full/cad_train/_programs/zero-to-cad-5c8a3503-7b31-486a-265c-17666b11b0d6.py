import sand3d as s3d

OUTER_DIAMETER = 90.0
HUB_DIAMETER = 30.0
PULLEY_WIDTH = 20.0
GROOVE_DIAMETER = 70.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 3.0
BALANCE_HOLE_DIAMETER = 8.0
BALANCE_HOLE_OFFSET_RADIUS = (HUB_DIAMETER / 2.0) + 10.0
CHAMFER_DISTANCE = 0.8
KEY_SLOT_LENGTH = 20.0
KEY_SLOT_WIDTH = 6.0

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(pulley, HUB_DIAMETER)
groove_outer = s3d.cylinder("groove_outer", GROOVE_DIAMETER + GROOVE_WIDTH, GROOVE_DEPTH)
groove_inner = s3d.cylinder("groove_inner", GROOVE_DIAMETER - GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=PULLEY_WIDTH - GROOVE_DEPTH)
s3d.cut(pulley, groove)
s3d.hole(pulley, BALANCE_HOLE_DIAMETER, on=[(BALANCE_HOLE_OFFSET_RADIUS, 0), (-BALANCE_HOLE_OFFSET_RADIUS, 0)])
slot = s3d.at(s3d.extrude("slot", s3d.rect(KEY_SLOT_LENGTH, KEY_SLOT_WIDTH), PULLEY_WIDTH + 2.0 * CHAMFER_DISTANCE), x=HUB_DIAMETER / 4.0, z=-CHAMFER_DISTANCE)
s3d.cut(pulley, slot)
s3d.chamfer(pulley, CHAMFER_DISTANCE, edges="slot.side")