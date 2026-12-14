import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 40.0
WALL_THICKNESS = 4.0
LENGTH = 100.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 8.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
HOLE_SPACING = 30.0

# The side opening removes the x=0 wall; the boss relief removes the adjoining floor.
section = s3d.poly([(-38, -20), (38, -20), (38, 20), (-38, 20), (-38, 16), (34, 16), (34, -16), (-8, -16)])
channel = s3d.extrude("channel", section, LENGTH)
s3d.chamfer(channel, FILLET_RADIUS, angle=20)
hole_frames = s3d.grid(2, 1, HOLE_SPACING, on=s3d.Frame((38, 0, LENGTH-HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)