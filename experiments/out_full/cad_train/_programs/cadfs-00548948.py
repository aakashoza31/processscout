import sand3d as s3d

OUTER_HALF = 292.1
OUTER_SIZE = 2 * OUTER_HALF
OUTER_STEP_HALF = 276.225
OUTER_STEP_SIZE = 2 * OUTER_STEP_HALF
INNER_STEP_HALF = 263.525
INNER_STEP_SIZE = 2 * INNER_STEP_HALF
BASE_HEIGHT = 25.4
OUTER_STEP_HEIGHT = 12.7
RAISED_RING_HEIGHT = 25.4

outer_step_width = OUTER_HALF - OUTER_STEP_HALF
ring_width = OUTER_STEP_HALF - INNER_STEP_HALF
part = s3d.box("Tray", OUTER_SIZE, OUTER_SIZE, BASE_HEIGHT)
outer_offset = OUTER_HALF - outer_step_width / 2
outer_north = s3d.at(s3d.box("Outer step north", OUTER_SIZE, outer_step_width, OUTER_STEP_HEIGHT), y=outer_offset, z=BASE_HEIGHT)
outer_south = s3d.at(s3d.box("Outer step south", OUTER_SIZE, outer_step_width, OUTER_STEP_HEIGHT), y=-outer_offset, z=BASE_HEIGHT)
outer_east = s3d.at(s3d.box("Outer step east", outer_step_width, OUTER_STEP_SIZE, OUTER_STEP_HEIGHT), x=outer_offset, z=BASE_HEIGHT)
outer_west = s3d.at(s3d.box("Outer step west", outer_step_width, OUTER_STEP_SIZE, OUTER_STEP_HEIGHT), x=-outer_offset, z=BASE_HEIGHT)
s3d.join(part, outer_north, outer_south, outer_east, outer_west)
ring_offset = OUTER_STEP_HALF - ring_width / 2
ring_north = s3d.at(s3d.box("Raised ring north", OUTER_STEP_SIZE, ring_width, RAISED_RING_HEIGHT), y=ring_offset, z=BASE_HEIGHT)
ring_south = s3d.at(s3d.box("Raised ring south", OUTER_STEP_SIZE, ring_width, RAISED_RING_HEIGHT), y=-ring_offset, z=BASE_HEIGHT)
ring_east = s3d.at(s3d.box("Raised ring east", ring_width, INNER_STEP_SIZE, RAISED_RING_HEIGHT), x=ring_offset, z=BASE_HEIGHT)
ring_west = s3d.at(s3d.box("Raised ring west", ring_width, INNER_STEP_SIZE, RAISED_RING_HEIGHT), x=-ring_offset, z=BASE_HEIGHT)
s3d.join(part, ring_north, ring_south, ring_east, ring_west)