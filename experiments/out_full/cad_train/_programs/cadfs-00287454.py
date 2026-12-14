import sand3d as s3d
END_RADIUS = 3.302
BAR_HALF_WIDTH = 3.048
BAR_WIDTH = 2.0 * BAR_HALF_WIDTH
BAR_END = 23.52
BAR_LENGTH = 2.0 * BAR_END
THICKNESS = 5.08
SLOT_HALF_WIDTH = 1.143
SLOT_WIDTH = 2.0 * SLOT_HALF_WIDTH
SLOT_LENGTH = 18.034 - 7.366
HOLE_DIAMETER = 1.27
HOLE_HEIGHT = 2.62
FILLET_RADIUS = 0.635
spine = s3d.box("spine", BAR_WIDTH, BAR_LENGTH, THICKNESS)
lower = s3d.at(s3d.cylinder("lower_end", 2.0 * END_RADIUS, THICKNESS), y=-BAR_END)
upper = s3d.at(s3d.cylinder("upper_end", 2.0 * END_RADIUS, THICKNESS), y=BAR_END)
s3d.join(spine, lower, upper)
slots = s3d.at(s3d.box("slot_tool", SLOT_WIDTH, SLOT_LENGTH, THICKNESS + 2.0), z=-1.0, on=s3d.grid(1, 2, 0, BAR_LENGTH - 25.4))
s3d.cut(spine, slots)
hole_frames = [s3d.Frame((0, y - BAR_END, HOLE_HEIGHT), normal=(1, 0, 0)) for y in (12.73, 23.52, 34.32)]
s3d.hole(spine, HOLE_DIAMETER, on=hole_frames)
s3d.soften(spine, FILLET_RADIUS, angle=30)