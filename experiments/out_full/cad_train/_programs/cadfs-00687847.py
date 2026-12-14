import sand3d as s3d

LENGTH = 78.0
WIDTH = 20.0
THICKNESS = 15.0
SLOT_CENTER_OFFSET = 18.5
SLOT_RADIUS = 7.0
SLOT_DEPTH = 4.0
FLOOR_HOLE_RADIUS = 3.0
FLOOR_HOLE_DEPTH = 4.0
SIDE_HOLE_OFFSET = 32.0
SIDE_HOLE_RADIUS = 2.5
COUNTERBORE_RADIUS = 3.5
COUNTERBORE_DEPTH = 4.0

body = s3d.box("Body", LENGTH, WIDTH, THICKNESS)
slot = s3d.extrude("Capsule recess tool", s3d.slot(2 * SLOT_CENTER_OFFSET + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), SLOT_DEPTH)
slot = s3d.at(slot, z=THICKNESS - SLOT_DEPTH)
s3d.cut(body, slot)
s3d.hole(body, 2 * FLOOR_HOLE_RADIUS, depth=FLOOR_HOLE_DEPTH, on=s3d.ring(2, SLOT_CENTER_OFFSET).move(z=THICKNESS - SLOT_DEPTH))
side_frames = s3d.grid(2, 1, 2 * SIDE_HOLE_OFFSET, 0, on=s3d.Frame((0, -WIDTH / 2, THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, on=side_frames)
for_y_plus = s3d.grid(2, 1, 2 * SIDE_HOLE_OFFSET, 0, on=s3d.Frame((0, WIDTH / 2, THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH), on=for_y_plus)
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH), on=side_frames)