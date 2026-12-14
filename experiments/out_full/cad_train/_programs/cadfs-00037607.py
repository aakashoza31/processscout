import sand3d as s3d

HUB_RADIUS = 12.5
BORE_RADIUS = 8
PLATE_THICKNESS = 3.5
RING_HEIGHT = 1
MARK_HEIGHT = 0.25
ARM_SHOULDER_X = 35
TIP_X = 116.39
TIP_HALF_WIDTH = 2.51
SLOT_LENGTH = 20
SLOT_WIDTH = 2
SLOT_CENTER_Y = 0.00671
MARK_INNER_RADIUS = 9
MARK_OUTER_RADIUS = 11
MARK_WIDTH = 1.5
MARK_COUNT = 20
CENTER_X = TIP_X / 2 - HUB_RADIUS / 2

plate = s3d.at(s3d.extrude("plate", s3d.circle(2 * HUB_RADIUS), PLATE_THICKNESS), x=-CENTER_X)
arm = s3d.extrude("arm", s3d.poly([(-CENTER_X, -HUB_RADIUS), (ARM_SHOULDER_X - CENTER_X, -HUB_RADIUS), (TIP_X - CENTER_X, -TIP_HALF_WIDTH), (TIP_X - CENTER_X, TIP_HALF_WIDTH), (ARM_SHOULDER_X - CENTER_X, HUB_RADIUS), (-CENTER_X, HUB_RADIUS)]), PLATE_THICKNESS)
s3d.join(plate, arm)
s3d.hole(plate, 2 * BORE_RADIUS, on=(-CENTER_X, 0))
ring = s3d.extrude("raised ring", s3d.circle(2 * HUB_RADIUS), RING_HEIGHT, on=s3d.Frame((-CENTER_X, 0, PLATE_THICKNESS)))
s3d.hole(ring, 2 * BORE_RADIUS, on=(-CENTER_X, 0))
s3d.join(plate, ring)
marks = s3d.extrude("ring mark", s3d.rect(MARK_OUTER_RADIUS - MARK_INNER_RADIUS, MARK_WIDTH), MARK_HEIGHT)
marks = s3d.at(marks, z=PLATE_THICKNESS + RING_HEIGHT)
marks = s3d.at(marks, on=s3d.ring(MARK_COUNT, (MARK_INNER_RADIUS + MARK_OUTER_RADIUS) / 2, on=s3d.Frame((-CENTER_X, 0, 0))))
s3d.join(plate, marks)
slot_center_x = TIP_X - SLOT_LENGTH / 2 - CENTER_X
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=3, on=s3d.Frame((slot_center_x, SLOT_CENTER_Y, PLATE_THICKNESS)))