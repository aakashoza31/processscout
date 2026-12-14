import sand3d as s3d

TABLE_WIDTH = 400
TOP_THICKNESS = 20
TOP_BOTTOM_Z = 380
LEG_HEIGHT = TOP_BOTTOM_Z
LEG_OUTER = TABLE_WIDTH / 2
LEG_INNER = 180
LEG_STEP = 155
SHELF_WIDTH = 2 * LEG_INNER
SHELF_THICKNESS = 10
SHELF_BOTTOM_Z = 240

main = s3d.box("Tabletop", TABLE_WIDTH, TABLE_WIDTH, TOP_THICKNESS)
main = s3d.at(main, z=TOP_BOTTOM_Z)
shelf = s3d.box("Shelf", SHELF_WIDTH, SHELF_WIDTH, SHELF_THICKNESS)
shelf = s3d.at(shelf, z=SHELF_BOTTOM_Z)
leg_outline = [(-LEG_OUTER, LEG_OUTER), (-LEG_OUTER, LEG_STEP), (-LEG_INNER, LEG_STEP), (-LEG_INNER, LEG_INNER), (-LEG_STEP, LEG_INNER), (-LEG_STEP, LEG_OUTER)]
leg = s3d.extrude("Leg", s3d.poly(leg_outline), LEG_HEIGHT)
leg_x = s3d.transform(s3d.copy(leg), mirror="x")
leg_y = s3d.transform(s3d.copy(leg), mirror="y")
leg_xy = s3d.transform(s3d.transform(s3d.copy(leg), mirror="x"), mirror="y")
main = s3d.join(main, shelf, leg, leg_x, leg_y, leg_xy)
