import sand3d as s3d

LEG_LENGTH = 80.0
INNER_RADIUS = 6.0
OUTER_RADIUS = 12.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 4.0
CHAMFER = 0.5

elbow = s3d.revolve("Elbow", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS + LEG_LENGTH, LEG_LENGTH), (INNER_RADIUS + LEG_LENGTH, LEG_LENGTH)])
elbow = s3d.transform(elbow, rx=-90, y=-LEG_LENGTH / 2, z=OUTER_RADIUS + LEG_LENGTH)
frames = [s3d.Frame((INNER_RADIUS + WALL_THICKNESS / 2, 0, LEG_LENGTH * 0.3), normal=(0, 1, 0)), s3d.Frame((INNER_RADIUS + WALL_THICKNESS / 2, 0, LEG_LENGTH * 0.7), normal=(0, 1, 0))]
s3d.hole(elbow, HOLE_DIAMETER, on=frames)
slot = s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, LEG_LENGTH * 1.2)
slot = s3d.at(slot, x=OUTER_RADIUS + SLOT_DEPTH / 2, y=0, z=LEG_LENGTH / 2)
s3d.cut(elbow, slot)
s3d.chamfer(elbow, CHAMFER)