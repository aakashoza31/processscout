import sand3d as s3d
LENGTH = 152.4
WIDTH = 101.6
THICKNESS = 4.3
NOTCH_DEPTH = 3.175
NOTCH_WIDTH = 3.175
LONGITUDINAL_PITCH = LENGTH / 7
TRANSVERSE_PITCH = 17.27
plate = s3d.extrude("notched_plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
long_tool = s3d.extrude("long_notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), THICKNESS)
long_frames = s3d.grid(6, 1, LONGITUDINAL_PITCH).move(y=-WIDTH / 2 + NOTCH_DEPTH / 2)
long_tools = s3d.at(long_tool, on=long_frames)
long_top_tool = s3d.extrude("long_notch_top", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), THICKNESS)
long_top = s3d.at(long_top_tool, on=s3d.grid(6, 1, LONGITUDINAL_PITCH).move(y=WIDTH / 2 - NOTCH_DEPTH / 2))
side_tool = s3d.extrude("side_notch", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), THICKNESS)
side_right = s3d.at(side_tool, on=s3d.grid(1, 5, 0, TRANSVERSE_PITCH).move(x=LENGTH / 2 - NOTCH_DEPTH / 2).move(y=0))
side_left_tool = s3d.extrude("side_notch_left", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), THICKNESS)
side_left = s3d.at(side_left_tool, on=s3d.grid(1, 5, 0, TRANSVERSE_PITCH).move(x=-LENGTH / 2 + NOTCH_DEPTH / 2))
s3d.cut(plate, long_tools, long_top, side_right, side_left)