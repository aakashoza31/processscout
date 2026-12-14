import sand3d as s3d

MAIN_RADIUS = 67.14
MAIN_START = 25.4
MAIN_DEPTH = 4495.8
BASE_HALF_X = 74.44
BASE_HALF_Y = 75.03
BASE_DEPTH = 635.0
UPPER_HALF_X = 74.86
UPPER_HALF_Y = 75.26
UPPER_START = 370.84
UPPER_DEPTH = 142.24
CROSS_RADIUS = 56.98
CROSS_CENTER_Z = 441.96
CROSS_HALF_LENGTH = 1344.86
END_RADIUS = 20.32
END_CENTER_X = 1294.06
END_CENTER_Z = 441.96
END_LENGTH = 152.4

shaft = s3d.at(s3d.cylinder("main_shaft", 2 * MAIN_RADIUS, MAIN_DEPTH), z=MAIN_START)
base = s3d.at(s3d.box("base_block", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_DEPTH), z=MAIN_START)
upper = s3d.at(s3d.box("upper_block", 2 * UPPER_HALF_X, 2 * UPPER_HALF_Y, UPPER_DEPTH), z=UPPER_START)
cross_frame = s3d.Frame((-CROSS_HALF_LENGTH, 0, CROSS_CENTER_Z), normal=(1, 0, 0))
transverse = s3d.extrude("transverse_bar", s3d.polygon(8, 2 * CROSS_RADIUS), 2 * CROSS_HALF_LENGTH, on=cross_frame)
end_frames = [s3d.Frame((x, -END_LENGTH / 2, END_CENTER_Z), normal=(0, 1, 0)) for x in (-END_CENTER_X, END_CENTER_X)]
end_tool = s3d.extrude("end_member", s3d.polygon(8, 2 * END_RADIUS), END_LENGTH)
end_members = s3d.at(end_tool, on=end_frames)
s3d.join(shaft, base, upper, transverse, end_members)
