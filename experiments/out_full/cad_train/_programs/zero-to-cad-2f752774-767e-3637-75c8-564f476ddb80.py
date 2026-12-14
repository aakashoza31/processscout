import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 20.0
CHANNEL_WIDTH = 30.0
SIDE_THICKNESS = 5.0
BASE_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 10.0
CHAMFER_DIST = 1.0
TOTAL_WIDTH = 2 * SIDE_THICKNESS + CHANNEL_WIDTH
CUTTER_EXTRA = CHAMFER_DIST + 2.0

rail = s3d.extrude("rail", s3d.rect(RAIL_LENGTH, TOTAL_WIDTH), RAIL_HEIGHT)
channel = s3d.at(s3d.box("channel cutter", RAIL_LENGTH + 2 * CUTTER_EXTRA, CHANNEL_WIDTH, RAIL_HEIGHT - BASE_THICKNESS + CUTTER_EXTRA), z=BASE_THICKNESS - CUTTER_EXTRA / 2)
s3d.cut(rail, channel)
s3d.chamfer(rail, CHAMFER_DIST, angle=1.0)

rib_count = int(RAIL_LENGTH // RIB_SPACING) + 1
rib_z = BASE_THICKNESS + RIB_HEIGHT / 2
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(y=-(TOTAL_WIDTH - SIDE_THICKNESS) / 2, z=rib_z) + s3d.grid(rib_count, 1, RIB_SPACING).move(y=(TOTAL_WIDTH - SIDE_THICKNESS) / 2, z=rib_z)
rib_tool = s3d.extrude("rib cutter", s3d.rect(RIB_WIDTH, SIDE_THICKNESS + CUTTER_EXTRA), RIB_HEIGHT, both=True)
s3d.cut(rail, s3d.at(rib_tool, on=rib_frames))

hole_count_x = int(RAIL_LENGTH // HOLE_SPACING_X) + 1
hole_count_y = int(CHANNEL_WIDTH // HOLE_SPACING_Y) + 1
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(hole_count_x, hole_count_y, HOLE_SPACING_X, HOLE_SPACING_Y))