import sand3d as s3d

MAIN_OUTER_RADIUS = 225
MAIN_INNER_RADIUS = 175
COLLAR_OUTER_RADIUS = 224
COLLAR_INNER_RADIUS = 176
MAIN_BOTTOM = -325
MAIN_TOP = 320
COLLAR_HEIGHT = 40
MAIN_BODY_TOP = 280
MAIN_BODY_BOTTOM = -285
BRANCH_LENGTH = 375
BRANCH_OUTER_RADIUS = 225
BRANCH_BORE_RADIUS = 150
MAIN_BORE_RADIUS = 200
BORE_DEPTH = 1200

main = s3d.at(s3d.cylinder("main", MAIN_OUTER_RADIUS * 2, MAIN_BODY_TOP - MAIN_BODY_BOTTOM), z=MAIN_BODY_BOTTOM + 325)
top = s3d.at(s3d.cylinder("top collar", COLLAR_OUTER_RADIUS * 2, COLLAR_HEIGHT), z=MAIN_BODY_TOP + 325)
bottom = s3d.at(s3d.cylinder("bottom collar", COLLAR_OUTER_RADIUS * 2, COLLAR_HEIGHT), z=MAIN_BOTTOM + 325)
branch = s3d.at(s3d.cylinder("branch", BRANCH_OUTER_RADIUS * 2, BRANCH_LENGTH), x=0, ry=-90, z=325)
s3d.join(main, top, bottom, branch)
s3d.hole(main, MAIN_BORE_RADIUS * 2, depth=BORE_DEPTH, on=(0, 0, (MAIN_TOP + MAIN_BOTTOM) / 2 + 325))
branch_bore = s3d.at(s3d.cylinder("branch bore", BRANCH_BORE_RADIUS * 2, BRANCH_LENGTH + MAIN_BORE_RADIUS * 2), x=MAIN_BORE_RADIUS, ry=-90, z=325)
s3d.cut(main, branch_bore)