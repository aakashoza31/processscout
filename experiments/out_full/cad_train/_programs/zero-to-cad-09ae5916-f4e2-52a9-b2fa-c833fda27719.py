import sand3d as s3d
LENGTH = 100.0
OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 40.0
FLANGE_THK = 8.0
WEB_THK = 6.0
RIB_HEIGHT = 10.0
RIB_THK = 4.0
CHAMFER = 1.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 8.0
HOLE_MARGIN = 12.0
HOLE_SPACING = 20.0
half_w = OVERALL_WIDTH / 2
half_h = OVERALL_HEIGHT / 2
profile = s3d.poly([(-half_w+2, -half_h), (half_w+2, -half_h), (half_w+2, half_h), (half_w-FLANGE_THK+2, half_h), (half_w-FLANGE_THK+2, -half_h+WEB_THK), (-half_w+FLANGE_THK+2, -half_h+WEB_THK), (-half_w+FLANGE_THK+2, half_h), (-half_w+2, half_h), (-half_w+2, RIB_HEIGHT/2+WEB_THK/2), (-(half_w+RIB_THK)+2, RIB_HEIGHT/2+WEB_THK/2), (-(half_w+RIB_THK)+2, -RIB_HEIGHT/2+WEB_THK/2), (-half_w+2, -RIB_HEIGHT/2+WEB_THK/2)], chamfer=CHAMFER)
channel = s3d.extrude("Channel", profile, LENGTH)
drill_frames = [s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 22), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 42), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(channel, HOLE_DIAMETER, on=drill_frames, depth=OVERALL_WIDTH+2*CHAMFER)
left_frames = [s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 2), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 22), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OVERALL_WIDTH/2-RIB_THK+2, 0, 42), normal=(-1, 0, 0), up=(0, 0, 1))]
right_frames = [s3d.Frame((OVERALL_WIDTH/2+2, 0, 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((OVERALL_WIDTH/2+2, 0, 22), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((OVERALL_WIDTH/2+2, 0, 42), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(channel, HOLE_DIAMETER, on=left_frames, depth=OVERALL_WIDTH+2*CHAMFER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(channel, HOLE_DIAMETER, on=right_frames, depth=OVERALL_WIDTH+2*CHAMFER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))