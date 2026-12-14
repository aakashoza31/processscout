import sand3d as s3d

PIVOT_TOTAL_LENGTH = 80.0
START_WIDTH = 40.0
MID_WIDTH = 30.0
END_WIDTH = 40.0
START_DEPTH = 20.0
MID_DEPTH = 15.0
END_DEPTH = 20.0
STEP_COUNT = 5
BEARING_RADIUS = 6.0
BEARING_DEPTH = 8.0
THROUGH_HOLE_RADIUS = 4.0
CHAMFER_DISTANCE = 0.5

section_0 = s3d.at(s3d.rect(START_WIDTH, START_DEPTH), z=0)
section_1 = s3d.at(s3d.rect(35.0, 17.5), z=20.0)
section_2 = s3d.at(s3d.rect(MID_WIDTH, MID_DEPTH), z=40.0)
section_3 = s3d.at(s3d.rect(35.0, 17.5), z=60.0)
section_4 = s3d.at(s3d.rect(END_WIDTH, END_DEPTH), z=PIVOT_TOTAL_LENGTH)
body = s3d.loft("Pivot", section_0, section_1, section_2, section_3, section_4, follow=True)
s3d.hole(body, THROUGH_HOLE_RADIUS * 2)
bearing_frame = s3d.Frame((0, 0, PIVOT_TOTAL_LENGTH / 2), normal=(0, 0, -1))
s3d.hole(body, BEARING_RADIUS * 2, depth=BEARING_DEPTH, on=bearing_frame)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="start end", angle=30)