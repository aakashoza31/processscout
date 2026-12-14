import sand3d as s3d

OUTER_DIAMETER = 203.2
BORE_DIAMETER = 63.5
SLOT_END_DIAMETER = 12.7
SLOT_CENTER_RADIUS = 50.8
THICKNESS = 25.4

part = s3d.cylinder("Slotted disk", OUTER_DIAMETER, THICKNESS)
s3d.hole(part, BORE_DIAMETER)
slot_tool = s3d.extrude("radial slot cutter", s3d.slot(OUTER_DIAMETER + SLOT_END_DIAMETER, SLOT_END_DIAMETER), THICKNESS + 2)
slot_frames = s3d.ring(4, SLOT_CENTER_RADIUS).move(x=SLOT_CENTER_RADIUS + (OUTER_DIAMETER + SLOT_END_DIAMETER) / 4)
slot_frames.extend(s3d.ring(2, SLOT_CENTER_RADIUS, start=30, angle=120).move(x=SLOT_CENTER_RADIUS + (OUTER_DIAMETER + SLOT_END_DIAMETER) / 4))
slot_frames = [frame.move(z=-1) for frame in slot_frames]
s3d.cut(part, s3d.at(slot_tool, on=slot_frames))