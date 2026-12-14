import sand3d as s3d

BODY_RADIUS = 8.0
BODY_HEIGHT = 20.0
HOLE_DIAMETER = 2.0
HOLE_OFFSET = 3.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 8.0
SLOT_HEIGHT = 8.0

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, HOLE_OFFSET, HOLE_OFFSET), normal=(1, 0, 0)))
rect = s3d.extrude("slot mouth", s3d.rect(SLOT_WIDTH, SLOT_DEPTH * 1.1), SLOT_HEIGHT)
rect = s3d.at(rect, y=-BODY_RADIUS + SLOT_DEPTH / 2, z=0)
end = s3d.cylinder("slot end", SLOT_WIDTH, SLOT_HEIGHT)
end = s3d.at(end, y=-BODY_RADIUS + SLOT_DEPTH, z=0)
s3d.join(rect, end)
s3d.cut(body, rect)