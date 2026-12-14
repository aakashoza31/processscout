import sand3d as s3d
BODY_LENGTH = 30.0
BODY_WIDTH = 12.0
BODY_THICKNESS = 3.0
INNER_HOLE_RADIUS = 4.0
POCKET_LEFT = 2.0
POCKET_RIGHT = 28.0
POCKET_BOTTOM = 2.0
POCKET_TOP = 10.0
POCKET_DEPTH = 1.0
base = s3d.at(s3d.box("base", BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS), x=2.98, y=0)
end = s3d.at(s3d.cylinder("rounded end", BODY_WIDTH, BODY_THICKNESS), x=-12.02, y=0)
s3d.join(base, end)
s3d.hole(base, INNER_HOLE_RADIUS * 2, on=(-12.02, 0))
s3d.pocket(base, s3d.rect(POCKET_RIGHT - POCKET_LEFT, POCKET_TOP - POCKET_BOTTOM), depth=POCKET_DEPTH, on=base.face("top").move(x=2.98, y=0))