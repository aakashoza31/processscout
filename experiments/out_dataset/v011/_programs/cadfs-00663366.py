import sand3d as s3d

TUBE_LENGTH = 15.9
OUTER_RADIUS = 2.499
INNER_RADIUS = 1.999
END_RADIUS = 3.0
COLLAR_RADIUS = 2.75
END_THICKNESS = 1.0
COLLAR_THICKNESS = 1.0
SLOT_WIDTH = 0.5
SLOT_LENGTH = 3.0

HALF_LENGTH = TUBE_LENGTH / 2
part = s3d.cylinder("Part", 2 * OUTER_RADIUS, TUBE_LENGTH)
ends = [s3d.at(s3d.cylinder("End flange", 2 * END_RADIUS, END_THICKNESS), z=z) for z in (0, TUBE_LENGTH - END_THICKNESS)]
s3d.join(part, ends, s3d.at(s3d.cylinder("Center collar", 2 * COLLAR_RADIUS, COLLAR_THICKNESS), z=HALF_LENGTH - COLLAR_THICKNESS / 2))
s3d.hole(part, 2 * INNER_RADIUS)
slot_tool = s3d.box("Slot cutter", END_RADIUS + 1, SLOT_WIDTH, SLOT_LENGTH)
for z in (0, TUBE_LENGTH - SLOT_LENGTH):
    cutters = s3d.at(s3d.copy(slot_tool), on=s3d.grid(2, 1, 2 * (OUTER_RADIUS + 0.1)).move(z=z))
    s3d.cut(part, cutters)
s3d.delete(slot_tool)