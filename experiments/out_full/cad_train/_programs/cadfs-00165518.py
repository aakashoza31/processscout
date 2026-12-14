import sand3d as s3d
OUTER_RADIUS = 300
RECESS_RADIUS = 200
BORE_RADIUS = 100
BODY_HEIGHT = 550
RECESS_DEPTH = 150
TAB_HALF_WIDTH = 180
TAB_INNER_X = 240
TAB_SHOULDER_X = 540
TAB_OUTER_X = 640
TAB_END_RADIUS = 100
TAB_HEIGHT = 250
TAB_HOLE_RADIUS = 60
TAB_HOLE_X = 490
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
recess = s3d.at(s3d.cylinder("Recess tool", RECESS_RADIUS * 2, RECESS_DEPTH), z=BODY_HEIGHT - RECESS_DEPTH)
s3d.cut(body, recess)
s3d.hole(body, BORE_RADIUS * 2)
left_profile = s3d.poly([(-TAB_INNER_X,TAB_HALF_WIDTH),(-TAB_SHOULDER_X,TAB_HALF_WIDTH),s3d.arc(center=(-TAB_SHOULDER_X,TAB_HALF_WIDTH-TAB_END_RADIUS),r=TAB_END_RADIUS,start=90,end=180),(-TAB_OUTER_X,-TAB_HALF_WIDTH+TAB_END_RADIUS),s3d.arc(center=(-TAB_SHOULDER_X,-TAB_HALF_WIDTH+TAB_END_RADIUS),r=TAB_END_RADIUS,start=180,end=270),(-TAB_INNER_X,-TAB_HALF_WIDTH)])
tabs = s3d.at(s3d.extrude("Tabs", left_profile, TAB_HEIGHT), z=BODY_HEIGHT-TAB_HEIGHT)
right_profile = s3d.mirror(left_profile, flip='x')
right = s3d.at(s3d.extrude("Right tab", right_profile, TAB_HEIGHT), z=BODY_HEIGHT-TAB_HEIGHT)
s3d.join(body, tabs, right)
s3d.hole(body, TAB_HOLE_RADIUS*2, on=[(-TAB_HOLE_X,0),(TAB_HOLE_X,0)])