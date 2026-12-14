import sand3d as s3d

PLATE_WIDTH = 127.0
PLATE_HEIGHT = 190.5
PLATE_THICKNESS = 19.05
KNUCKLE_LENGTH = 30.226
KNUCKLE_OUTER_RADIUS = 10.4775
KNUCKLE_INNER_RADIUS = 8.001
KNUCKLE_HEIGHT = 98.425
KNUCKLE_DEPTH = 12.7
KNUCKLE_COUNT = 2

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), y=-6.826)
end_offset = PLATE_WIDTH / 2 - KNUCKLE_LENGTH / 2
barrel_frames = [s3d.Frame((-end_offset, KNUCKLE_DEPTH - 6.826, KNUCKLE_HEIGHT + 95.25), normal=(1, 0, 0)), s3d.Frame((end_offset, KNUCKLE_DEPTH - 6.826, KNUCKLE_HEIGHT + 95.25), normal=(1, 0, 0))]
outer = s3d.at(s3d.extrude("KnuckleOuter", s3d.circle(KNUCKLE_OUTER_RADIUS * 2), KNUCKLE_LENGTH, both=True), on=barrel_frames)
s3d.join(plate, outer)
s3d.hole(plate, KNUCKLE_INNER_RADIUS * 2, depth=KNUCKLE_LENGTH, on=barrel_frames)
