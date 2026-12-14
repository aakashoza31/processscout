import sand3d as s3d
OVERALL_WIDTH = 2794
OVERALL_HEIGHT = 2032
MAIN_DEPTH = 635
STEP_DEPTH = 889
STEP_LOW_Z = 635
STEP_HIGH_Z = 1524
MIDDLE_LOW_Z = 889
LEFT_STEP_WIDTH = 889
RIGHT_STEP_START = 1905
HOLE_SPACING_X = 1270
HOLE_X_LEFT = 762
HOLE_Z = 1397
HOLE_DIAMETER = 254
COUNTERBORE_DIAMETER = 381
COUNTERBORE_DEPTH = 254
body = s3d.extrude("body", s3d.rect(OVERALL_WIDTH, MAIN_DEPTH), OVERALL_HEIGHT)
left = s3d.at(s3d.box("left step", LEFT_STEP_WIDTH, STEP_DEPTH, STEP_HIGH_Z - STEP_LOW_Z), x=-(OVERALL_WIDTH-LEFT_STEP_WIDTH)/2, y=-(MAIN_DEPTH+STEP_DEPTH)/2, z=STEP_LOW_Z)
middle_width = RIGHT_STEP_START - LEFT_STEP_WIDTH
middle = s3d.at(s3d.box("middle step", middle_width, STEP_DEPTH, STEP_HIGH_Z - MIDDLE_LOW_Z), x=(LEFT_STEP_WIDTH+middle_width/2-OVERALL_WIDTH/2), y=-(MAIN_DEPTH+STEP_DEPTH)/2, z=MIDDLE_LOW_Z)
right_width = OVERALL_WIDTH - RIGHT_STEP_START
right = s3d.at(s3d.box("right step", right_width, STEP_DEPTH, STEP_HIGH_Z - STEP_LOW_Z), x=(RIGHT_STEP_START+right_width/2-OVERALL_WIDTH/2), y=-(MAIN_DEPTH+STEP_DEPTH)/2, z=STEP_LOW_Z)
s3d.join(body, left, middle, right)
frames = s3d.ring(2, HOLE_SPACING_X/2).move(x=0, y=0, z=HOLE_Z).move(x=0)
# The two ring positions are centred at the specified hole pair; their axis is along Y.
frames = [s3d.Frame((x, 0, HOLE_Z), normal=(0,1,0)) for x in (HOLE_X_LEFT-OVERALL_WIDTH/2, HOLE_X_LEFT+HOLE_SPACING_X-OVERALL_WIDTH/2)]
s3d.hole(body, HOLE_DIAMETER, on=frames, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.transform(body, y=MAIN_DEPTH/2)