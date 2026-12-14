import sand3d as s3d

BASE_LENGTH = 200.0
BASE_WIDTH = 90.0
BASE_THICKNESS = 8.0
RAIL_HEIGHT = 30.0
RAIL_WIDTH = 15.0
RAIL_OVERLAP = 0.5
RAIL_SLOT_WIDTH = 1.5
RAIL_SEGMENT_COUNT = 8
RAIL_PITCH = BASE_LENGTH / RAIL_SEGMENT_COUNT
RAIL_SEGMENT_LENGTH = RAIL_PITCH - RAIL_SLOT_WIDTH
BASE_X = BASE_LENGTH / 2.0
BASE_Y = BASE_WIDTH / 2.0
RAIL_Y = BASE_Y - RAIL_WIDTH / 2.0
RAIL_BOTTOM = BASE_THICKNESS - RAIL_OVERLAP
RAIL_CENTER_Z = RAIL_BOTTOM + (RAIL_HEIGHT + RAIL_OVERLAP) / 2.0
RAIL_BOX_HEIGHT = RAIL_HEIGHT + RAIL_OVERLAP

floor = s3d.box("floor", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rail_profile = s3d.rect(RAIL_SEGMENT_LENGTH, RAIL_WIDTH)
rails = s3d.extrude("rails", rail_profile, RAIL_BOX_HEIGHT)
rails = s3d.at(rails, x=-BASE_X + RAIL_SEGMENT_LENGTH / 2.0, y=-RAIL_Y, z=RAIL_BOTTOM)
rail_copies = [rails]
for index in range(1, RAIL_SEGMENT_COUNT):
    rail_copies.append(s3d.at(s3d.copy(rails), x=-BASE_X + RAIL_SEGMENT_LENGTH / 2.0 + index * RAIL_PITCH))
for side in (-1, 1):
    for index in range(RAIL_SEGMENT_COUNT):
        if side == -1 and index == 0:
            continue
        rail_copies.append(s3d.at(s3d.copy(rails), x=-BASE_X + RAIL_SEGMENT_LENGTH / 2.0 + index * RAIL_PITCH, y=side * RAIL_Y))
result = s3d.join(floor, *rail_copies)