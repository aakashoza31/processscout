import sand3d as s3d

WIDTH = 31.75
HEIGHT = 31.75
THICKNESS = 6.35
DEPTH = 88.9
HOLE_RADIUS = THICKNESS
HOLE_MARGIN = THICKNESS
HOLE_HEIGHT = 22.225
HOLE_OFFSET = 12.7
HOLE_SPACING = 63.5
HOLE_COUNT = 2

profile_frame = s3d.Frame((0, DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
profile = s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, THICKNESS), (-WIDTH / 2 + THICKNESS, THICKNESS), (-WIDTH / 2 + THICKNESS, HEIGHT), (-WIDTH / 2, HEIGHT)])
bracket = s3d.extrude("L_bracket", profile, DEPTH, on=profile_frame)
hole_frames = [s3d.Frame((-WIDTH / 2 + THICKNESS / 2, HOLE_OFFSET - DEPTH / 2, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-WIDTH / 2 + THICKNESS / 2, HOLE_OFFSET + HOLE_SPACING - DEPTH / 2, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(bracket, 2 * HOLE_RADIUS, on=hole_frames)
