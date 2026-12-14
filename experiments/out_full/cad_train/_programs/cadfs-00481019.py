import sand3d as s3d

LENGTH = 237.3
OVERALL_WIDTH = 8.2
OVERALL_HEIGHT = 12.9
WALL = 1.3
LOWER_STEP_HEIGHT = 3.25
UPPER_STEP_BOTTOM = 9.65
SIDE_HOLE_RADIUS = 3.15
TOP_HOLE_RADIUS = 2.75
HOLE_PITCH = 7.86
HOLE_COUNT = 30
SIDE_HOLE_Z = 6.45
TOP_HOLE_Y = 0
TOP_HOLE_DEPTH = 9.3
FIRST_HOLE_X = 4.6

profile = s3d.poly([(-4.1, 0), (4.1, 0), (4.1, LOWER_STEP_HEIGHT), (2.8, LOWER_STEP_HEIGHT), (2.8, UPPER_STEP_BOTTOM), (4.1, UPPER_STEP_BOTTOM), (4.1, OVERALL_HEIGHT), (-4.1, OVERALL_HEIGHT), (-4.1, UPPER_STEP_BOTTOM), (-2.8, UPPER_STEP_BOTTOM), (-2.8, LOWER_STEP_HEIGHT), (-4.1, LOWER_STEP_HEIGHT)])
rail = s3d.extrude("ParametricRail", profile, LENGTH, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
xs = s3d.grid(HOLE_COUNT, 1, HOLE_PITCH).move(x=FIRST_HOLE_X - LENGTH / 2 + (HOLE_COUNT - 1) * HOLE_PITCH / 2)
side_frames = xs.move(y=0, z=SIDE_HOLE_Z).turn(rx=90)
s3d.hole(rail, SIDE_HOLE_RADIUS * 2, depth=OVERALL_WIDTH + 12, on=side_frames)
top_frames = xs.move(y=TOP_HOLE_Y, z=OVERALL_HEIGHT)
s3d.hole(rail, TOP_HOLE_RADIUS * 2, depth=TOP_HOLE_DEPTH, on=top_frames)
through_frames = s3d.grid(5, 1, HOLE_PITCH).move(x=FIRST_HOLE_X - LENGTH / 2 + 9 * HOLE_PITCH + 2 * HOLE_PITCH, y=TOP_HOLE_Y, z=OVERALL_HEIGHT)
s3d.hole(rail, TOP_HOLE_RADIUS * 2, depth=OVERALL_HEIGHT + 12, on=through_frames)
