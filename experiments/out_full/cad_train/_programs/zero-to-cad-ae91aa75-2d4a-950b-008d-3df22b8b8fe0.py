import sand3d as s3d

FRAME_WIDTH = 100.0
FRAME_HEIGHT = 60.0
FRAME_DEPTH = 40.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 2.0
FOOT_PAD_WIDTH = 20.0
FOOT_PAD_THICKNESS = 4.0
CABLE_TRAY_WIDTH = 30.0
CABLE_TRAY_HEIGHT = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 1.0

frame = s3d.extrude("HydraulicFrame", s3d.poly([(-49, -20), (49, -20), (50, -19), (50, 19), (49, 20), (-49, 20), (-50, 19), (-50, -19)]), FRAME_HEIGHT)
opening = s3d.extrude("opening", s3d.poly([(-44, -15), (44, -15), (45, -14), (45, 14), (44, 15), (-44, 15), (-45, 14), (-45, -14)]), FRAME_HEIGHT)
s3d.cut(frame, opening)
tray = s3d.box("tray cutter", WALL_THICKNESS + 0.5, CABLE_TRAY_WIDTH, CABLE_TRAY_HEIGHT)
s3d.at(tray, x=47.25, z=FRAME_HEIGHT / 2 - CABLE_TRAY_HEIGHT / 2)
s3d.cut(frame, tray)
gap = s3d.box("split cutter", FRAME_WIDTH + 2, SPLIT_GAP, FRAME_HEIGHT)
s3d.at(gap, x=(FRAME_WIDTH + 2) / 2)
s3d.cut(frame, gap)
pads = s3d.box("foot pads", FOOT_PAD_WIDTH, FOOT_PAD_WIDTH, FOOT_PAD_THICKNESS)
pads = s3d.at(pads, on=s3d.grid(2, 2, FRAME_WIDTH - FOOT_PAD_WIDTH, FRAME_DEPTH - FOOT_PAD_WIDTH), z=-FOOT_PAD_THICKNESS)
s3d.join(frame, pads)