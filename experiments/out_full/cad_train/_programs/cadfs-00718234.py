import sand3d as s3d

HALF_LENGTH = 115
HALF_HEIGHT = 57
PLATE_DEPTH = 76
PLATE_OFFSET = 25
NOTCH_WIDTH = 38
NOTCH_HEIGHT = 20
END_CUT_WIDTH = 38
END_CUT_DEPTH = 38
END_CUT_START = 38

plate = s3d.box("Plate", 2 * HALF_LENGTH, PLATE_DEPTH, 2 * HALF_HEIGHT)
notch = s3d.extrude("Side notch cutter", s3d.rect(2 * HALF_LENGTH + 2, NOTCH_WIDTH), NOTCH_HEIGHT)
notch = s3d.at(notch, y=PLATE_DEPTH / 2 - NOTCH_WIDTH / 2, z=2 * HALF_HEIGHT - NOTCH_HEIGHT)
s3d.cut(plate, notch)
end_cutter = s3d.extrude("End cut cutter", s3d.rect(END_CUT_WIDTH, END_CUT_DEPTH), 2 * HALF_HEIGHT + 2)
end_cut_frames = s3d.grid(2, 1, 2 * (HALF_LENGTH - END_CUT_WIDTH / 2)).move(y=PLATE_DEPTH / 2 - NOTCH_WIDTH / 2)
end_cutters = s3d.at(end_cutter, on=end_cut_frames, z=-1)
s3d.cut(plate, end_cutters)