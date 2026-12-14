import sand3d as s3d

BASE_LENGTH = 70
BASE_WIDTH = 30
BASE_THICKNESS = 8
HUB_RADIUS = 10
HUB_HEIGHT = 20
SLOT_WIDTH = 5
SLOT_LENGTH = BASE_LENGTH - 20
HOLE_DIAMETER = 5
HOLE_SPACING = 12
HUB_OVERLAP = 2

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
hub_x = -(BASE_LENGTH / 2) + HUB_RADIUS - HUB_OVERLAP
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT), x=hub_x, z=BASE_THICKNESS / 2)
s3d.join(base, hub)
slot_y_offset = (BASE_WIDTH / 2) - (SLOT_WIDTH / 2) - 2
cut_depth = BASE_THICKNESS + HUB_HEIGHT + 1
slot_bottom = BASE_THICKNESS / 2 - cut_depth + BASE_THICKNESS / 2
slot_top = BASE_THICKNESS / 2 + BASE_THICKNESS / 2
slot_center_z = (slot_top + slot_bottom) / 2
slot_frames = [s3d.Frame((0, slot_y_offset, slot_center_z)), s3d.Frame((0, -slot_y_offset, slot_center_z))]
slot_template = s3d.extrude("slot_cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), cut_depth, both=True)
slot_tool = s3d.at(slot_template, on=slot_frames)
s3d.cut(base, slot_tool)
hole_x = -(BASE_LENGTH / 2) + HUB_RADIUS
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, 5, 0, HOLE_SPACING).move(x=hole_x, z=BASE_THICKNESS / 2))