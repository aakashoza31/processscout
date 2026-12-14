import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 60.0
RAIL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_DEPTH = 2.0
RIB_SPAN = 8.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 0.1

base = s3d.at(s3d.box("rail", RAIL_WIDTH, WALL_THICKNESS, RAIL_LENGTH), y=-RAIL_HEIGHT / 2 + WALL_THICKNESS / 2, z=RAIL_LENGTH / 2)
left = s3d.at(s3d.box("left flange", WALL_THICKNESS, RAIL_HEIGHT - WALL_THICKNESS, RAIL_LENGTH), x=-RAIL_WIDTH / 2 + WALL_THICKNESS / 2, y=WALL_THICKNESS / 2)
right = s3d.at(s3d.box("right flange", WALL_THICKNESS, RAIL_HEIGHT - WALL_THICKNESS, RAIL_LENGTH), x=RAIL_WIDTH / 2 - WALL_THICKNESS / 2, y=WALL_THICKNESS / 2)
s3d.join(base, left, right)
s3d.chamfer(base, CHAMFER_SIZE)
positions = [6, 18, 30, 42, 54, 66, 78, 90]
left_frames = [s3d.Frame((-RAIL_WIDTH / 2 - RIB_DEPTH / 2, RAIL_HEIGHT / 2 - RAIL_HEIGHT / 2 + WALL_THICKNESS / 2, z)) for z in positions]
right_frames = [s3d.Frame((RAIL_WIDTH / 2 + RIB_DEPTH / 2, RAIL_HEIGHT / 2 - RAIL_HEIGHT / 2 + WALL_THICKNESS / 2, z)) for z in positions]
left_ribs = s3d.at(s3d.box("left rib", RIB_DEPTH + CHAMFER_SIZE * 4, RIB_WIDTH, RIB_SPAN), on=left_frames)
right_ribs = s3d.at(s3d.box("right rib", RIB_DEPTH + CHAMFER_SIZE * 4, RIB_WIDTH, RIB_SPAN), on=right_frames)
s3d.join(base, left_ribs, right_ribs)