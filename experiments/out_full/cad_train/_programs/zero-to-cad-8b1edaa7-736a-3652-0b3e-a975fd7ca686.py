import sand3d as s3d

TOTAL_HEIGHT = 60.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
PAD_RADIUS = 10.0
PAD_HEIGHT = TOTAL_HEIGHT / 2
PAD_DEPTH = 3.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 20.0
VENT_SLOT_COUNT = 8
VENT_SLOT_Z = TOTAL_HEIGHT / 2
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 15.0

X_SHIFT = -5.774
body = s3d.cylinder("Body", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
body = s3d.at(body, x=X_SHIFT)
cavity = s3d.cylinder("Cavity", 2 * INNER_RADIUS, TOTAL_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=X_SHIFT, z=WALL_THICKNESS)
s3d.cut(body, cavity)
pad = s3d.cylinder("Pad", 2 * PAD_RADIUS, PAD_DEPTH)
pad = s3d.at(pad, x=OUTER_RADIUS + PAD_DEPTH / 2 + X_SHIFT, z=TOTAL_HEIGHT - PAD_DEPTH / 2)
s3d.join(body, pad)
slots = s3d.extrude("Vent slots", s3d.rect(VENT_SLOT_WIDTH, WALL_THICKNESS * 0.6), VENT_SLOT_HEIGHT)
slots = s3d.at(slots, z=TOTAL_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2, on=s3d.ring(VENT_SLOT_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2).move(x=X_SHIFT))
s3d.cut(body, slots)
holes = s3d.cylinder("Mount holes", MOUNT_HOLE_DIA, TOTAL_HEIGHT + 2)
holes = s3d.at(holes, z=-1, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET).move(x=X_SHIFT))
s3d.cut(body, holes)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
