import sand3d as s3d

OUTER_RADIUS = 30
THICKNESS = 5
INNER_RADIUS = OUTER_RADIUS - THICKNESS
PROFILE_HEIGHT = 70
SLOT_WIDTH = 20
SLOT_HEIGHT = 30
CHAMFER_DISTANCE = 2
HOLE_DIAMETER = 6
VENT_WIDTH = 5
VENT_HEIGHT = 3
VENT_SPACING = 12
CUTTER_EXTRA_DEPTH = THICKNESS + 0.2

shell = s3d.tube("result", OUTER_RADIUS * 2, INNER_RADIUS * 2, PROFILE_HEIGHT)
slot_center_x = OUTER_RADIUS - THICKNESS / 2
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=CHAMFER_DISTANCE), CUTTER_EXTRA_DEPTH, both=True, on=s3d.Frame((slot_center_x, 0, PROFILE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(shell, slot)
radial_hole = s3d.at(s3d.cylinder("radial hole cutter", HOLE_DIAMETER, CUTTER_EXTRA_DEPTH), x=INNER_RADIUS + THICKNESS / 2, z=PROFILE_HEIGHT / 2, ry=90)
s3d.cut(shell, radial_hole)
vent_count = PROFILE_HEIGHT // VENT_SPACING
vent_frames = s3d.grid(1, vent_count, px=0, py=VENT_SPACING).move(x=INNER_RADIUS - THICKNESS / 2, y=-VENT_SPACING / 2 + 1, z=PROFILE_HEIGHT / 2)
vents = s3d.at(s3d.box("vent cutter", VENT_WIDTH, VENT_HEIGHT, CUTTER_EXTRA_DEPTH), on=vent_frames)
s3d.cut(shell, vents)