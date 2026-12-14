import sand3d as s3d

KNOB_LENGTH = 80
KNOB_WIDTH = 30
KNOB_HEIGHT = 12
WALL_THICKNESS = 0.6
BEARING_DIAMETER = 20
BEARING_DEPTH = 8
TOP_RADIUS = 15
CHAMFER_DIST = 0.5
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 4
SLOT_WIDTH = 3
SLOT_LENGTH_FACTOR = 0.8

base = s3d.extrude("Knob", s3d.rect(KNOB_LENGTH, KNOB_WIDTH, r=FILLET_RADIUS), KNOB_HEIGHT, taper=CHAMFER_DIST)
s3d.pocket(base, s3d.circle(BEARING_DIAMETER), depth=BEARING_DEPTH, on=base.face("top"))
pad = s3d.cylinder("FingertipDome", TOP_RADIUS * 2, TOP_RADIUS / 2)
pad = s3d.at(pad, z=KNOB_HEIGHT)
pad = s3d.chamfer(pad, TOP_RADIUS / 4, edges="top", angle=45)
s3d.join(base, pad)
slot_tool = s3d.box("SlotCutter", KNOB_LENGTH * SLOT_LENGTH_FACTOR, KNOB_HEIGHT + 2 * CHAMFER_DIST, SLOT_WIDTH)
slot_tool = s3d.at(slot_tool, z=KNOB_HEIGHT / 2 - SLOT_WIDTH / 2)
slot_frames = [s3d.Frame((0, KNOB_WIDTH / 2 - KNOB_HEIGHT / 2, 0)), s3d.Frame((0, -(KNOB_WIDTH / 2 - KNOB_HEIGHT / 2), 0))]
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
hole_tool = s3d.cylinder("MountHoleCutter", MOUNT_HOLE_DIA, KNOB_LENGTH + 2 * CHAMFER_DIST)
hole_tool = s3d.at(hole_tool, x=-(KNOB_LENGTH + 2 * CHAMFER_DIST) / 2, y=0, z=KNOB_HEIGHT / 2, ry=90)
s3d.cut(base, hole_tool)
