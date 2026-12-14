import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
COVER_HEIGHT = 30.0
CLEARANCE_DIAMETER = 40.0
CLEARANCE_DEPTH = 20.0
VENT_WIDTH = 8.0
VENT_HEIGHT = 12.0
VENT_COUNT = 2
VENT_ANGLE_SPACING = 180.0
CHAMFER_SIZE = 0.8

cover = s3d.tube("cover", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, COVER_HEIGHT)
vent_box_thickness = WALL_THICKNESS + 0.5
cutter_depth = vent_box_thickness + WALL_THICKNESS
vent_tool = s3d.box("vent cutter", cutter_depth, VENT_WIDTH, VENT_HEIGHT)
vent_frames = s3d.ring(VENT_COUNT, (OUTER_DIAMETER - vent_box_thickness) / 2, start=0, angle=VENT_ANGLE_SPACING).move(z=(COVER_HEIGHT - VENT_HEIGHT) / 2)
s3d.cut(cover, s3d.at(vent_tool, on=vent_frames))
s3d.chamfer(cover, CHAMFER_SIZE)
