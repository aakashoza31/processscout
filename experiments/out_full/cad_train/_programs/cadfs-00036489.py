import sand3d as s3d

BASE_RADIUS = 16.5
BASE_THICKNESS = 8.0
RECESS_RADIUS = 1.05
RECESS_DEPTH = 2.5
PIN_RADIUS = 1.0
PIN_HEIGHT = 2.5

base = s3d.cylinder("Disk", BASE_RADIUS * 2, BASE_THICKNESS)
s3d.hole(base, RECESS_RADIUS * 2, depth=RECESS_DEPTH, on=[(0.0, 15.05), (15.0, 0.05), (0.0, -14.95)])
pin_frames = [s3d.Frame((0.0, 15.0, BASE_THICKNESS - 0.01)), s3d.Frame((15.0, 0.0, BASE_THICKNESS - 0.01)), s3d.Frame((0.0, -15.0, BASE_THICKNESS - 0.01))]
pins = s3d.at(s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_HEIGHT), on=pin_frames)
s3d.join(base, pins)