import sand3d as s3d

GRID_PITCH = 8
HOLE_RADIUS_LARGE = 5
HOLE_RADIUS_SMALL = 2.5
PLATE_MARGIN = 5.5
GRID_MIN = -32
GRID_MAX = 0
PLATE_THICKNESS = 6
PLATE_SIDE = GRID_MAX - GRID_MIN + 2 * PLATE_MARGIN
GRID_COUNT = (GRID_MAX - GRID_MIN) // GRID_PITCH + 1

plate = s3d.box("Perforated plate", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
large_tool = s3d.cylinder("large hole cutter", HOLE_RADIUS_LARGE * 2, PLATE_THICKNESS + 2)
small_tool = s3d.cylinder("small hole cutter", HOLE_RADIUS_SMALL * 2, PLATE_THICKNESS + 2)
large_a = s3d.at(s3d.copy(large_tool), on=s3d.grid(3, 1, GRID_PITCH * 2).move(y=-16))
large_b = s3d.at(s3d.copy(large_tool), on=s3d.grid(2, 1, GRID_PITCH * 2).move(y=-8))
large_c = s3d.at(s3d.copy(large_tool), on=s3d.grid(3, 1, GRID_PITCH * 2).move(y=0))
large_d = s3d.at(s3d.copy(large_tool), on=s3d.grid(2, 1, GRID_PITCH * 2).move(y=8))
large_e = s3d.at(large_tool, on=s3d.grid(3, 1, GRID_PITCH * 2).move(y=16))
small_a = s3d.at(s3d.copy(small_tool), on=s3d.grid(2, 1, GRID_PITCH * 2).move(y=-16))
small_b = s3d.at(s3d.copy(small_tool), on=s3d.grid(3, 1, GRID_PITCH * 2).move(y=-8))
small_c = s3d.at(s3d.copy(small_tool), on=s3d.grid(2, 1, GRID_PITCH * 2).move(y=0))
small_d = s3d.at(s3d.copy(small_tool), on=s3d.grid(3, 1, GRID_PITCH * 2).move(y=8))
small_e = s3d.at(small_tool, on=s3d.grid(2, 1, GRID_PITCH * 2).move(y=16))
s3d.cut(plate, large_a, large_b, large_c, large_d, large_e, small_a, small_b, small_c, small_d, small_e)