import sand3d as s3d

LENGTH = 101.6
WIDTH = 31.75
THICKNESS = 12.7
SLOT_RADIUS = 3.97
SLOT_STRAIGHT = 12.7
SLOT_PITCH = 30.0
SLOT_FIRST_CENTER = 20.8
SIDE_HOLE_RADIUS = 2.7051
SIDE_HOLE_Y_OFFSET = 6.35
SIDE_HOLE_Z = 6.35
SIDE_HOLE_DEPTH = 12.7

plate = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
slot_tool = s3d.extrude("Slot cutter", s3d.slot(SLOT_STRAIGHT + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), THICKNESS)
slot_tool = s3d.at(slot_tool, rz=90)
slot_frames = s3d.grid(3, 1, SLOT_PITCH).move(x=SLOT_FIRST_CENTER - LENGTH / 2)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
end_frames = [
s3d.Frame((-LENGTH / 2, -WIDTH / 2 + SIDE_HOLE_Y_OFFSET, SIDE_HOLE_Z), normal=(1, 0, 0)),
s3d.Frame((-LENGTH / 2, WIDTH / 2 - SIDE_HOLE_Y_OFFSET, SIDE_HOLE_Z), normal=(1, 0, 0)),
s3d.Frame((LENGTH / 2, -WIDTH / 2 + SIDE_HOLE_Y_OFFSET, SIDE_HOLE_Z), normal=(-1, 0, 0)),
s3d.Frame((LENGTH / 2, WIDTH / 2 - SIDE_HOLE_Y_OFFSET, SIDE_HOLE_Z), normal=(-1, 0, 0)),
]
s3d.hole(plate, 2 * SIDE_HOLE_RADIUS, depth=SIDE_HOLE_DEPTH + 1, on=end_frames)
